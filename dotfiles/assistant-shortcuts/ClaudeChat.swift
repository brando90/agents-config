import AppKit
import ApplicationServices

final class ClaudeChat {
    private var submission = 0

    static func accepts(_ name: String) -> Bool {
        ["Write your prompt to Claude", "Incognito chat. Write your prompt to Claude",
         "Write your reply to Claude", "Prompt"].contains(name)
    }

    private struct Node {
        let element: AXUIElement
        let role: String
        let name: String
        let children: [AXUIElement]

        init?(_ element: AXUIElement) {
            let keys = [kAXRoleAttribute, kAXTitleAttribute, kAXDescriptionAttribute, kAXChildrenAttribute]
            var result: CFArray?
            guard AXUIElementCopyMultipleAttributeValues(element, keys as CFArray, [], &result) == .success,
                  let values = result as? [Any], values.count == keys.count,
                  let role = values[0] as? String else { return nil }
            self.element = element
            self.role = role
            let title = values[1] as? String ?? ""
            name = title.isEmpty ? values[2] as? String ?? "" : title
            children = values[3] as? [AXUIElement] ?? []
        }
    }

    private func children(_ e: AXUIElement) -> [AXUIElement] {
        attribute(e, kAXChildrenAttribute) as? [AXUIElement] ?? []
    }

    // The composer and its transcript share an ancestor, also in a detached window.
    private func transcriptList(for composer: AXUIElement) -> AXUIElement? {
        var child = composer
        var visited = 0
        for _ in 0..<20 {
            guard let parent = elementAttribute(child, kAXParentAttribute), let group = Node(parent),
                  group.role != "AXWebArea", group.role != "AXWindow" else { break }
            var candidates = group.children.filter { !CFEqual($0, child) }.map { ($0, 0) }
            while let (candidate, depth) = candidates.popLast() {
                visited += 1
                guard visited <= 240 else { return nil }
                guard let node = Node(candidate), node.role == "AXGroup" else { continue }
                if node.name == "Chat messages" { return node.children.last }
                if depth < 5 && node.name.isEmpty {
                    candidates.append(contentsOf: node.children.reversed().map { ($0, depth + 1) })
                }
            }
            if group.name == "Primary pane" { break }
            child = parent
        }
        return nil
    }

    private func waitingAction(in wrapper: AXUIElement) -> AXUIElement? {
        guard let wrapperNode = Node(wrapper) else { return nil }
        // Code exposes each numbered message directly; Chat wraps its message
        // in another group. Only inspect the native toolbar in either case.
        let messages = wrapperNode.name.hasPrefix("Message ") ? [wrapper] : wrapperNode.children
        for message in messages {
            for element in children(message) {
                guard let toolbar = Node(element), toolbar.role == "AXToolbar",
                      ["Send queued message", "Message actions"].contains(toolbar.name) else { continue }
                for child in toolbar.children {
                    guard let node = Node(child) else { continue }
                    if node.role == "AXButton", node.name == "Send now" { return child }
                    for button in node.children {
                        if let action = Node(button), action.role == "AXButton", action.name == "Send now" {
                            return button
                        }
                    }
                }
            }
        }
        return nil
    }

    // The Code rich-text field sometimes exposes its draft in child static
    // text nodes before AXValue changes. Empty paragraphs also have a child.
    private func hasDraft(_ composer: AXUIElement) -> Bool {
        if !textAttribute(composer, kAXValueAttribute).isEmpty { return true }
        var pending = children(composer)
        while let item = pending.popLast() {
            guard let node = Node(item) else { continue }
            if ["AXImage", "AXAttachment"].contains(node.role) { return true }
            if node.role == "AXStaticText", !textAttribute(item, kAXValueAttribute).isEmpty { return true }
            pending.append(contentsOf: node.children)
        }
        return false
    }

    private func queuedAction(for composer: AXUIElement) -> AXUIElement? {
        // Claude places the deferred queue next to the composer. Its controls
        // occur together, so a button in another transcript cannot qualify.
        var child = composer
        for _ in 0..<16 {
            guard let parent = elementAttribute(child, kAXParentAttribute), let group = Node(parent),
                  group.role == "AXGroup" else { break }
            for sibling in group.children where !CFEqual(sibling, child) {
                guard let row = Node(sibling), row.role == "AXGroup", row.name != "Chat messages" else { continue }
                let controls = row.children.compactMap(Node.init).filter { $0.role == "AXButton" }
                if controls.contains(where: { $0.name == "Remove from queue" }),
                   let send = controls.first(where: { $0.name == "Send now" }) { return send.element }
            }
            child = parent
        }
        return nil
    }

    // Native Return can post a waiting user message. Promote only a newly
    // appended wrapper in this transcript. Its rendered text can differ from
    // the draft because of Markdown, attachments, or pasted multiline text.
    private func promoteNewMessage(in list: AXUIElement, app: AXUIElement, pid: pid_t, serial: Int) {
        let existing = children(list)
        let window = elementAttribute(app, kAXFocusedWindowAttribute)
        func poll(_ remaining: Int) {
            guard serial == submission, NSWorkspace.shared.frontmostApplication?.processIdentifier == pid,
                  let window, let current = elementAttribute(app, kAXFocusedWindowAttribute),
                  CFEqual(window, current) else { return }
            let messages = children(list)
            // Long conversations may virtualize messages at the head. Retain
            // the newest surviving anchor to distinguish appends from remounts.
            guard let last = existing.last(where: { old in messages.suffix(12).contains(where: { CFEqual(old, $0) }) }),
                  let index = messages.lastIndex(where: { CFEqual(last, $0) }) else { return }
            let actions = messages.suffix(from: index + 1).compactMap(waitingAction)
            if actions.count > 1 { return }
            if let action = actions.first,
               AXUIElementPerformAction(action, kAXPressAction as CFString) == .success { return }
            if remaining > 0 {
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.09) { poll(remaining - 1) }
            }
        }
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.06) { poll(30) }
    }

    func handle(app: AXUIElement, composer: AXUIElement, event: CGEvent, pid: pid_t) -> Bool {
        let key = event.getIntegerValueField(.keyboardEventKeycode)
        guard key == 36 || key == 76 else { return false }
        let chord = event.flags.intersection(chordFlags)
        guard chord.isEmpty || chord == .maskCommand || chord == .maskControl else { return false }
        if event.getIntegerValueField(.keyboardEventAutorepeat) != 0 { return true }
        submission += 1
        let code = [kAXTitleAttribute, kAXDescriptionAttribute].contains { textAttribute(composer, $0) == "Prompt" }
        let list = code || !chord.isEmpty ? transcriptList(for: composer) : nil
        if code && list == nil {
            // Modified Return in the Code launcher also opens a fresh draft.
            // Either submit chord here should open the newly started session.
            event.flags.subtract(chordFlags)
            return false
        }
        if chord.isEmpty {
            // Queue for later also submits normally when the chat is idle.
            event.flags.insert(.maskCommand)
            return false
        }
        if !hasDraft(composer) {
            let pending = queuedAction(for: composer) ?? list.flatMap { children($0).suffix(8).compactMap(waitingAction).first }
            if let pending, AXUIElementPerformAction(pending, kAXPressAction as CFString) == .success { return true }
        }
        if let list { promoteNewMessage(in: list, app: app, pid: pid, serial: submission) }
        event.flags.subtract(chordFlags)
        return false
    }
}
