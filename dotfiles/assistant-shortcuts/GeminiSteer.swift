import AppKit
import ApplicationServices

// The Gemini composer queues Return. Its queued-message tray exposes a native
// Send action per row, which Gemini describes as steering the current task.
final class GeminiSteer: NSObject {
    private let sendHelp = "Sends this message now to steer the current task"
    private var serial = 0
    private var held: [Pending] = []
    private var queueTimer: Timer?
    private var statusItem: NSStatusItem?
    private let store = FileManager.default.homeDirectoryForCurrentUser
        .appendingPathComponent("Library/Application Support/Assistant Shortcuts/Gemini Pending", isDirectory: true)
    private var notice = ""
    private var awaitBusy: Chat?
    private var sendTime = Date.distantPast

    override init() {
        super.init()
        let files = (try? FileManager.default.contentsOfDirectory(at: store, includingPropertiesForKeys: nil)) ?? []
        for path in files where path.pathExtension == "json" {
            if let data = try? Data(contentsOf: path), let draft = try? JSONDecoder().decode(Draft.self, from: data),
               draft.id.uuidString == path.deletingPathExtension().lastPathComponent {
                held.append(Pending(draft: draft, context: nil, phase: .recover))
            }
        }
        if !held.isEmpty { show("Recovered drafts are available to copy.") }
    }

    deinit {
        queueTimer?.invalidate()
        if let statusItem { NSStatusBar.system.removeStatusItem(statusItem) }
    }

    // Read a group of AX attributes in one round trip. Unsupported attributes
    // are AXValue errors and deliberately fail the casts below.
    private struct Node {
        let element: AXUIElement
        let role: String
        let names: [String]
        let children: [AXUIElement]
        let identifier: String?

        init?(_ element: AXUIElement) {
            let keys = [kAXRoleAttribute, kAXTitleAttribute, kAXDescriptionAttribute,
                        kAXHelpAttribute, kAXIdentifierAttribute, kAXChildrenAttribute]
            var result: CFArray?
            guard AXUIElementCopyMultipleAttributeValues(element, keys as CFArray, [], &result) == .success,
                  let values = result as? [Any], values.count == keys.count,
                  let role = values[0] as? String else { return nil }
            self.element = element
            self.role = role
            names = values[1...4].compactMap { $0 as? String }
            identifier = values[4] as? String
            children = values[5] as? [AXUIElement] ?? []
        }

        var isQueueTray: Bool {
            names.contains("chatInput.queuedPromptsTray") || names.contains("Queued messages") ||
            names.contains("Queued · Sends when Gemini finishes")
        }

        var isBusyButton: Bool {
            role == "AXButton" && (identifier == "stop_button" ||
                names.contains { $0 == "Stop response" || $0 == "Queue message (⏎)" })
        }
    }

    private struct Row {
        let send: AXUIElement
        let textMatches: Bool
    }

    private struct Controls {
        var busy = false
        var nativeQueue = false
        var hasAttachment = false
        var submit: AXUIElement?
        var tray: AXUIElement?
        var rows: [Row] = []
    }

    // The order of existing rows must be preserved, and the newly appended
    // matching row must have a distinct AX button. A regenerated or reordered
    // list fails closed even when an older message has exactly the same text.
    private static func addedRow<ID>(
        old: [ID], current: [ID], matches: [Bool], same: (ID, ID) -> Bool
    ) -> Int? {
        guard current.count == old.count + 1, matches.count == current.count,
              matches.last == true, let candidate = current.last,
              zip(old, current).allSatisfy(same), !old.contains(where: { same($0, candidate) })
        else { return nil }
        return old.count
    }

    private func isComposer(_ element: AXUIElement) -> Bool {
        guard let node = Node(element), ["AXTextArea", "AXTextField"].contains(node.role) else { return false }
        let labels = node.names + [textAttribute(element, kAXPlaceholderValueAttribute)]
        return labels.contains {
            $0.hasPrefix("Enter your prompt for Gemini") || $0 == "Ask Gemini" ||
            $0 == "Message Gemini" || $0 == "What’s next?"
        }
    }

    // Search the siblings of the composer and its enclosing groups. Skip
    // transcript and sidebar collections; neither owns the queued-message tray.
    private func controls(around composer: AXUIElement, draft: String) -> Controls? {
        var result = Controls()
        var child = composer
        var inspected = 0
        for _ in 0..<16 {
            guard let parent = elementAttribute(child, kAXParentAttribute), let group = Node(parent) else { return nil }
            var pending = group.children.filter { !CFEqual($0, child) }.map { ($0, 0) }
            while let (element, depth) = pending.popLast() {
                inspected += 1
                guard inspected <= 225 else { return nil }
                guard let node = Node(element) else { return nil }
                if node.isQueueTray {
                    guard result.tray == nil, let entries = queueRows(in: node, matching: draft) else { return nil }
                    result.tray = element
                    result.rows = entries
                    continue
                }
                if node.isBusyButton { result.busy = true }
                if node.role == "AXButton" {
                    if node.names.contains("Queue message (⏎)") { result.nativeQueue = true }
                    if node.names.contains("send_button") || node.names.contains("Submit") { result.submit = element }
                    if node.names.contains(where: { $0.hasPrefix("Remove attachment") || $0.hasPrefix("Remove file") }) {
                        result.hasAttachment = true
                    }
                }
                if depth < 4, ["AXGroup", "AXSplitGroup", "AXLayoutArea"].contains(node.role) {
                    pending.append(contentsOf: node.children.reversed().map { ($0, depth + 1) })
                }
            }
            if group.role == "AXWindow" || group.role == "AXSheet" { return result }
            child = parent
        }
        return nil
    }

    private func queueRows(in tray: Node, matching draft: String) -> [Row]? {
        var visited = 0
        func inspect(_ node: Node, depth: Int) -> (rows: [Row], exactText: Bool)? {
            visited += 1
            guard visited <= 220, depth <= 14 else { return nil }
            if node.role == "AXButton" {
                let send = node.names.contains("chatInput.queuedPrompt.sendButton") ||
                           node.names.contains(sendHelp) || node.names.contains("Send")
                return (send ? [Row(send: node.element, textMatches: false)] : [], false)
            }
            var exact = false
            if ["AXStaticText", "AXTextArea"].contains(node.role) {
                exact = textAttribute(node.element, kAXValueAttribute) == draft || node.names.contains(draft)
            } else if node.role == "AXGroup", !node.isQueueTray {
                exact = node.names.contains(draft)
            }
            var rows: [Row] = []
            for child in node.children {
                guard let entry = Node(child), let nested = inspect(entry, depth: depth + 1) else { return nil }
                rows.append(contentsOf: nested.rows)
                exact = exact || nested.exactText
            }
            // Only assign text to a button when they share a subcontainer
            // beneath the tray that has precisely one Send button. Keep every
            // button in the output so sibling rows can never borrow a match.
            if depth > 0, rows.count == 1, exact { rows[0] = Row(send: rows[0].send, textMatches: true) }
            return (rows, exact)
        }
        return inspect(tray, depth: 0)?.rows
    }

    // A navigation click or another key can switch chats while SwiftUI reuses
    // the same window and text area. Count clicks only; no event data is read.
    private struct Navigation: Equatable {
        var serial: Int
        var clicks: [UInt32]
        var title: String
        var document: String
    }

    private func navigation(_ window: AXUIElement) -> Navigation {
        let counts = clickCounts()
        return Navigation(serial: serial, clicks: counts, title: textAttribute(window, kAXTitleAttribute),
                          document: textAttribute(window, kAXDocumentAttribute))
    }

    private func clickCounts() -> [UInt32] {
        [CGEventType.leftMouseDown, .rightMouseDown, .otherMouseDown].map {
            CGEventSource.counterForEventType(.combinedSessionState, eventType: $0)
        }
    }

    func prepare(app: AXUIElement, event: CGEvent) -> CGEventFlags? {
        let key = event.getIntegerValueField(.keyboardEventKeycode)
        let chord = event.flags.intersection(chordFlags)
        guard key == 36 || key == 76, chord == .maskCommand || chord == .maskControl,
              event.getIntegerValueField(.keyboardEventAutorepeat) == 0,
              let composer = elementAttribute(app, kAXFocusedUIElementAttribute), isComposer(composer),
              let window = elementAttribute(app, kAXFocusedWindowAttribute) else { return nil }
        let draft = textAttribute(composer, kAXValueAttribute)
        guard !draft.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty,
              let initial = controls(around: composer, draft: draft),
              initial.busy || chat(app: app, field: composer)?.inProgress == true else { return nil }
        if !initial.nativeQueue && initial.tray == nil {
            // Task's Enter can send guidance to its ongoing tool run. Chat has
            // no corresponding action when the native queued-message UI is off.
            return taskComposer(composer) ? event.flags.subtracting(chordFlags) : nil
        }

        let origin = navigation(window)
        let deadline = ProcessInfo.processInfo.systemUptime + 0.9
        let oldButtons = initial.rows.map(\.send)
        func poll() {
            guard ProcessInfo.processInfo.systemUptime <= deadline, self.serial == origin.serial,
                  let focused = elementAttribute(app, kAXFocusedUIElementAttribute), CFEqual(focused, composer),
                  let currentWindow = elementAttribute(app, kAXFocusedWindowAttribute), CFEqual(window, currentWindow),
                  self.navigation(currentWindow) == origin else { return }
            if let current = self.controls(around: composer, draft: draft), let tray = current.tray {
                if let original = initial.tray, !CFEqual(original, tray) { return }
                if let index = Self.addedRow(old: oldButtons, current: current.rows.map(\.send),
                                              matches: current.rows.map(\.textMatches), same: { CFEqual($0, $1) }),
                   textAttribute(composer, kAXValueAttribute).isEmpty {
                    let button = current.rows[index].send
                    if (attribute(button, kAXEnabledAttribute) as? Bool) == true {
                        _ = AXUIElementPerformAction(button, kAXPressAction as CFString)
                    }
                    return
                }
            }
            DispatchQueue.main.asyncAfter(deadline: .now() + .milliseconds(35), execute: poll)
        }
        DispatchQueue.main.asyncAfter(deadline: .now() + .milliseconds(12), execute: poll)
        return event.flags.subtracting(chordFlags)
    }

    static func selfTest() {
        func target(_ old: [Int], _ current: [Int], _ matches: [Bool]) -> Int? {
            addedRow(old: old, current: current, matches: matches, same: ==)
        }
        precondition(target([], [3], [true]) == 0)
        precondition(target([2, 1], [2, 1, 3], [true, true, true]) == 2)
        precondition(target([1], [1], [true]) == nil)
        precondition(target([1], [1, 2], [true, false]) == nil)
        precondition(target([1], [1, 1], [true, true]) == nil)
        precondition(target([1], [2, 1], [true, true]) == nil)
        precondition(target([1], [9, 2], [true, true]) == nil)
        precondition(target([1], [1, 2, 3], [false, true, true]) == nil)
        let original = Navigation(serial: 5, clicks: [1, 0, 0], title: "Chat A", document: "A")
        for change: (inout Navigation) -> Void in [
            { $0.serial += 1 }, { $0.clicks[0] += 1 }, { $0.title = "Chat B" }, { $0.document = "B" }
        ] {
            var current = original
            change(&current)
            precondition(current != original)
        }
    }
}

private extension GeminiSteer {
    struct Draft: Codable {
        var id = UUID()
        let title: String
        let text: String
    }

    struct Chat {
        let app: AXUIElement
        let window: AXUIElement
        let field: AXUIElement
        let conversationID: String
        let inProgress: Bool
        let title: String
    }

    enum Phase { case waiting, inserted, submitted, recover }
    struct Pending {
        let draft: Draft
        var context: Chat?
        var phase: Phase
        var pressedAt: Date?
    }
}

extension GeminiSteer {
    // Called for each key-down. True consumes Return; otherwise deliver the
    // possibly translated event to Gemini.
    func handle(app: AXUIElement, event: CGEvent) -> Bool {
        serial += 1
        let key = event.getIntegerValueField(.keyboardEventKeycode)
        guard key == 36 || key == 76 else { return false }
        let chord = event.flags.intersection(chordFlags)
        if !chord.isEmpty {
            if let flags = prepare(app: app, event: event) { event.flags = flags }
            return false
        }
        guard let field = elementAttribute(app, kAXFocusedUIElementAttribute), isComposer(field),
              let controls = controls(around: field, draft: ""),
              !controls.nativeQueue, controls.tray == nil else { return false }
        let selected = chat(app: app, field: field)
        guard controls.busy || selected?.inProgress == true else { return false }
        if event.getIntegerValueField(.keyboardEventAutorepeat) != 0 { return true }
        let text = textAttribute(field, kAXValueAttribute)
        guard !text.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty else { return false }
        guard !controls.hasAttachment, !text.contains("\u{fffc}"),
              let context = selected else {
            show("The draft is still in Gemini. The queue could not verify this chat or its attachments.")
            return true
        }
        let draft = Draft(title: context.title, text: text)
        do {
            let fs = FileManager.default
            try fs.createDirectory(at: store, withIntermediateDirectories: true, attributes: [.posixPermissions: 0o700])
            try fs.setAttributes([.posixPermissions: 0o700], ofItemAtPath: store.path)
            try JSONEncoder().encode(draft).write(to: file(draft), options: .atomic)
            try fs.setAttributes([.posixPermissions: 0o600], ofItemAtPath: file(draft).path)
        } catch {
            show("Could not save the queued draft. It is still in Gemini.")
            return true
        }
        let cleared = replace(field, expected: text, with: "")
        held.append(Pending(draft: draft, context: context, phase: cleared ? .waiting : .recover))
        show(cleared ? "" : "The draft was saved for recovery. Check Gemini before resending.")
        if queueTimer == nil {
            queueTimer = Timer.scheduledTimer(withTimeInterval: 0.35, repeats: true) { [weak self] _ in self?.deliver() }
        }
        return true
    }

    private func taskComposer(_ field: AXUIElement) -> Bool {
        guard let node = Node(field) else { return false }
        return node.names.contains("What’s next?") || node.names.contains("Assign a task")
    }

    private func file(_ draft: Draft) -> URL {
        store.appendingPathComponent(draft.id.uuidString + ".json")
    }

    // The window title alone cannot identify a conversation after a rename.
    // Gemini owns one selected conversation row in its sidebar.
    private func chat(app: AXUIElement, field: AXUIElement) -> Chat? {
        guard let window = elementAttribute(app, kAXFocusedWindowAttribute) else { return nil }
        var remaining = [window]
        var visited = 0
        while let item = remaining.popLast(), visited < 110 {
            visited += 1
            guard let node = Node(item) else { continue }
            if ["AXList", "AXTable", "AXOutline"].contains(node.role), node.names.contains("Sidebar") {
                let selected = attribute(item, kAXSelectedRowsAttribute) as? [AXUIElement] ??
                               attribute(item, kAXSelectedChildrenAttribute) as? [AXUIElement] ?? []
                let row: AXUIElement?
                if selected.count == 1 {
                    row = selected.first
                } else {
                    row = node.children.first { (attribute($0, kAXSelectedAttribute) as? Bool) == true }
                }
                guard let row, let selection = Node(row) else { return nil }
                // The AXRow is unlabeled. Its button carries the stable chat ID
                // and an accessible status even while a draft hides Stop.
                var descendants = selection.children
                var count = 0
                while let child = descendants.popLast(), count < 18 {
                    count += 1
                    guard let entry = Node(child) else { continue }
                    if entry.role == "AXButton", let id = entry.identifier,
                       id.hasPrefix("sidebar.conversation."), id.count > "sidebar.conversation.".count,
                       let label = entry.names.first(where: { !$0.isEmpty && $0 != id }) {
                        return Chat(app: app, window: window, field: field, conversationID: id,
                                    inProgress: label.hasSuffix(", In progress"), title: label)
                    }
                    descendants.append(contentsOf: entry.children)
                }
                return nil
            }
            if ["AXWindow", "AXGroup", "AXSplitGroup", "AXScrollArea"].contains(node.role) {
                remaining.append(contentsOf: node.children.reversed())
            }
        }
        return nil
    }

    private func belongs(_ old: Chat, to current: Chat) -> Bool {
        CFEqual(old.window, current.window) && old.conversationID == current.conversationID && CFEqual(old.field, current.field)
    }

    private func replace(_ field: AXUIElement, expected: String, with text: String) -> Bool {
        guard textAttribute(field, kAXValueAttribute) == expected else { return false }
        var range = CFRange(location: 0, length: expected.utf16.count)
        guard let selection = AXValueCreate(.cfRange, &range),
              AXUIElementSetAttributeValue(field, kAXSelectedTextRangeAttribute as CFString, selection) == .success,
              textAttribute(field, kAXValueAttribute) == expected,
              expected.isEmpty || textAttribute(field, kAXSelectedTextAttribute) == expected
        else { return false }
        return AXUIElementSetAttributeValue(field, kAXSelectedTextAttribute as CFString, text as CFString) == .success &&
               textAttribute(field, kAXValueAttribute) == text
    }

    private func deliver() {
        // One send per chat at a time. Confirm that Gemini consumed the text
        // before removing its recovery copy; never repeat an ambiguous press.
        var checked = Set<String>()
        for index in held.indices {
            let item = held[index]
            guard item.phase != .recover, let original = item.context,
                  let field = elementAttribute(original.app, kAXFocusedUIElementAttribute), CFEqual(field, original.field),
                  let current = chat(app: original.app, field: field), belongs(original, to: current),
                  checked.insert(current.conversationID).inserted else { continue }
            let state = controls(around: field, draft: "")
            guard let state else { return }
            let value = textAttribute(field, kAXValueAttribute)
            switch item.phase {
            case .waiting:
                guard !state.busy, !current.inProgress else {
                    if let previous = awaitBusy, belongs(previous, to: current) { awaitBusy = nil }
                    return
                }
                if let previous = awaitBusy, belongs(previous, to: current),
                   Date().timeIntervalSince(sendTime) < 5 { return }
                guard value.isEmpty, !state.hasAttachment else { return }
                if replace(field, expected: "", with: item.draft.text) { held[index].phase = .inserted }
                else { held[index].phase = .recover; show("Could not insert a queued draft. Use the menu to copy it.") }
            case .inserted:
                guard value == item.draft.text else {
                    held[index].phase = .recover
                    show("The input changed. The saved draft is available to copy.")
                    return
                }
                guard !state.busy, !current.inProgress, let button = state.submit,
                      (attribute(button, kAXEnabledAttribute) as? Bool) == true else { return }
                held[index].phase = .submitted
                held[index].pressedAt = Date()
                if AXUIElementPerformAction(button, kAXPressAction as CFString) != .success {
                    held[index].phase = .recover
                    show("Gemini did not confirm Send. Check the conversation before resending.")
                }
            case .submitted:
                if value.isEmpty {
                    try? FileManager.default.removeItem(at: file(item.draft))
                    held.remove(at: index)
                    sendTime = Date()
                    awaitBusy = state.busy || current.inProgress ? nil : current
                    show("")
                } else if let sent = item.pressedAt, Date().timeIntervalSince(sent) > 2 {
                    held[index].phase = .recover
                    show("Delivery is uncertain. Check the chat before resending.")
                }
            case .recover: break
            }
            return
        }
        if !held.contains(where: { $0.phase != .recover }) {
            queueTimer?.invalidate()
            queueTimer = nil
        }
    }

    private func show(_ message: String) {
        notice = message
        if held.isEmpty && notice.isEmpty {
            if let item = statusItem { NSStatusBar.system.removeStatusItem(item) }
            statusItem = nil
            return
        }
        let item = statusItem ?? NSStatusBar.system.statusItem(withLength: NSStatusItem.variableLength)
        statusItem = item
        item.button?.title = held.isEmpty ? "Gemini draft" : "Gemini · \(held.count) held"
        item.button?.toolTip = notice.isEmpty ? "Gemini queued follow-ups" : notice
        let menu = NSMenu()
        if !notice.isEmpty { menu.addItem(withTitle: notice, action: nil, keyEquivalent: "") }
        for entry in held {
            let copy = menu.addItem(withTitle: "Copy and remove: \(entry.draft.text.prefix(42))",
                                    action: #selector(recover(_:)), keyEquivalent: "")
            copy.target = self
            copy.representedObject = entry.draft.id as NSUUID
        }
        item.menu = menu
    }

    @objc private func recover(_ sender: NSMenuItem) {
        guard let id = sender.representedObject as? UUID, let index = held.firstIndex(where: { $0.draft.id == id }) else { return }
        let draft = held[index].draft
        NSPasteboard.general.clearContents()
        guard NSPasteboard.general.setString(draft.text, forType: .string) else { return }
        try? FileManager.default.removeItem(at: file(draft))
        held.remove(at: index)
        show("")
    }
}
