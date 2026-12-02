import AppKit
import ApplicationServices

// Grok exposes one Send action. Direct messages can redirect an ongoing run.
// Hold plain-text follow-ups locally, bound to the original direct chat.
final class GrokQueue: NSObject {
    private struct Chat {
        let field: AXUIElement
        let form: AXUIElement
        let pane: AXUIElement
        let row: AXUIElement
        let window: AXUIElement
        let rowID: String
        let name: String

        func matches(_ other: Chat) -> Bool {
            rowID == other.rowID && name == other.name && CFEqual(row, other.row)
                && CFEqual(window, other.window) && CFEqual(pane, other.pane)
                && CFEqual(field, other.field)
        }
    }

    private enum Phase {
        case clearing, waiting, inserted, submitted
    }

    private struct Saved: Codable {
        let id: UUID
        let name: String
        let text: String
    }

    private final class Pending {
        let chat: Chat
        let text: String
        let saved: Saved
        var phase = Phase.clearing
        var editedAt = Date.distantPast
        var paused = false
        var pressedAt = Date.distantPast
        init(_ text: String, chat: Chat) {
            self.text = text
            self.chat = chat
            saved = Saved(id: UUID(), name: chat.name, text: text)
        }
    }

    private let app: AXUIElement
    private let pid: pid_t
    private var trustedChat: Chat?
    private var queue: [Pending] = []
    private let store = FileManager.default.homeDirectoryForCurrentUser
        .appendingPathComponent("Library/Application Support/Assistant Shortcuts/Grok Pending", isDirectory: true)
    private var recovered: [Saved] = []
    private var status: NSStatusItem?
    private var timer: Timer?
    private var notice = ""
    private var noticeAt = Date.distantPast
    private var sentAt = Date.distantPast
    private var awaitingBusy: Chat?
    private var focusedPrivateChat: Chat?
    private var recentlyWorkingUntil = Date.distantPast
    private var capturing = false

    init(pid: pid_t, app: AXUIElement) {
        self.pid = pid
        self.app = app
        super.init()
        // Recovery entries never auto-send. A new process cannot attest to the
        // old conversation, or determine whether a crash followed a send.
        if let files = try? FileManager.default.contentsOfDirectory(at: store, includingPropertiesForKeys: nil) {
            for file in files where file.pathExtension == "json" {
                if let data = try? Data(contentsOf: file), let saved = try? JSONDecoder().decode(Saved.self, from: data),
                   saved.id.uuidString == file.deletingPathExtension().lastPathComponent { recovered.append(saved) }
            }
        }
        if !recovered.isEmpty { show("Recovered drafts are available to copy. Check the original chats before resending.") }
        timer = Timer.scheduledTimer(withTimeInterval: 0.55, repeats: true) { [weak self] _ in self?.poll() }
    }

    deinit {
        timer?.invalidate()
        if let status { NSStatusBar.system.removeStatusItem(status) }
    }

    // Return true to swallow an event, including a repeat of a key already held.
    func handle(_ event: CGEvent) -> Bool {
        let key = event.getIntegerValueField(.keyboardEventKeycode)
        guard key == 36 || key == 76,
              event.flags.intersection([.maskCommand, .maskControl, .maskAlternate, .maskShift, .maskSecondaryFn]).isEmpty,
              let chat = focusedPrivateChat ?? (Date() < recentlyWorkingUntil ? trustedChat : nil) else { return false }
        let focused = elementAttribute(app, kAXFocusedUIElementAttribute)
        if let focused, !CFEqual(focused, chat.field) { return false }
        let busy = Date() < recentlyWorkingUntil || workingState(chat) != false
        guard busy else {
            // Grok's sidebar can take a moment to reflect the outgoing turn.
            // Let the idle press follow the application's normal dispatch.
            if let focused, !empty(textAttribute(focused, kAXValueAttribute)) {
                recentlyWorkingUntil = Date().addingTimeInterval(8)
            }
            return false
        }
        if event.getIntegerValueField(.keyboardEventAutorepeat) != 0 || capturing { return true }
        guard let focused, let draft = attribute(focused, kAXValueAttribute) as? String else {
            DispatchQueue.main.async { [weak self] in self?.show("Grok kept the draft while its input was unavailable.") }
            return true
        }
        if draft.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty { return true }
        // App-directed key taps have a short deadline. Defer tree validation,
        // storage and editing until after the original event has been consumed.
        capturing = true
        DispatchQueue.main.async { [weak self] in
            guard let self else { return }
            defer { self.capturing = false }
            self.enqueue(draft, chat: chat)
        }
        return true
    }

    private func enqueue(_ draft: String, chat: Chat) {
        let editor = chat.field
        guard let focused = elementAttribute(app, kAXFocusedUIElementAttribute), CFEqual(focused, editor),
              let current = currentChat(for: focused), current.matches(chat), isPrivate(current),
              textAttribute(editor, kAXValueAttribute) == draft else {
            show("The chat or draft changed. Check the composer before sending.")
            return
        }
        guard plainDraft(draft, in: chat) else {
            show("Grok kept this formatted draft. Use ⌘Enter to send it now.")
            return
        }
        let pending = Pending(draft, chat: chat)
        do {
            try save(pending.saved)
        } catch {
            show("The queue could not save the draft. It is still in Grok.")
            return
        }
        // Retain the saved copy if Electron acknowledges an edit before its
        // accessibility value changes. Polling verifies the change separately.
        pending.editedAt = Date()
        queue.append(pending)
        if replace(editor, with: "", expected: draft) {
            show("")
        } else {
            pending.paused = true
            show("Grok did not confirm the edit. The queue retains a copy.")
        }
    }

    private func file(for saved: Saved) -> URL { store.appendingPathComponent(saved.id.uuidString + ".json") }

    private func save(_ record: Saved) throws {
        let manager = FileManager.default
        try manager.createDirectory(at: store, withIntermediateDirectories: true, attributes: [.posixPermissions: 0o700])
        try manager.setAttributes([.posixPermissions: 0o700], ofItemAtPath: store.path)
        let url = file(for: record)
        try JSONEncoder().encode(record).write(to: url, options: .atomic)
        try manager.setAttributes([.posixPermissions: 0o600], ofItemAtPath: url.path)
    }

    private func removeSaved(_ record: Saved) {
        try? FileManager.default.removeItem(at: file(for: record))
    }

    private func classes(_ el: AXUIElement) -> [String] {
        attribute(el, "AXDOMClassList") as? [String] ?? []
    }

    private func children(_ el: AXUIElement) -> [AXUIElement] {
        attribute(el, kAXChildrenAttribute) as? [AXUIElement] ?? []
    }

    private func isPrompt(_ element: AXUIElement) -> Bool {
        textAttribute(element, kAXRoleAttribute) == "AXTextArea"
            && textAttribute(element, kAXDescriptionAttribute) == "Prompt"
            && classes(element).contains("sand-prompt-field")
    }

    private func descendant(_ root: AXUIElement, depth: Int, where matches: (AXUIElement) -> Bool) -> AXUIElement? {
        if matches(root) { return root }
        guard depth > 0, ["AXGroup", "AXList", "AXNavigation", "AXWebArea", "AXScrollArea"].contains(textAttribute(root, kAXRoleAttribute)) else { return nil }
        for child in children(root) {
            if let result = descendant(child, depth: depth - 1, where: matches) { return result }
        }
        return nil
    }

    private func currentChat(for field: AXUIElement) -> Chat? {
        guard let window = elementAttribute(field, kAXWindowAttribute),
              let shell = elementAttribute(field, kAXParentAttribute), classes(shell).contains("sand-prompt-shell"),
              let form = elementAttribute(shell, kAXParentAttribute), classes(form).contains("sand-prompt-form") else { return nil }
        var ancestor = form
        var pane: AXUIElement?
        var name = ""
        for _ in 0..<9 {
            guard let parent = elementAttribute(ancestor, kAXParentAttribute) else { return nil }
            if classes(ancestor).contains("sand-chat-input-dock") {
                pane = parent
                name = textAttribute(parent, kAXTitleAttribute)
            }
            ancestor = parent
            if textAttribute(parent, kAXRoleAttribute) == "AXWebArea" { break }
        }
        guard let pane, !name.isEmpty, placeholderMatches(field, name: name) else { return nil }
        if let old = trustedChat, CFEqual(field, old.field), CFEqual(pane, old.pane), name == old.name,
           selected(old) { return old }
        // Skip the chat transcript entirely. The sidebar lives on a separate
        // top-level branch under the web area.
        guard let sidebar = descendant(ancestor, depth: 4, where: { classes($0).contains("sand-agents-sidebar") }),
              let row = descendant(sidebar, depth: 10, where: {
                  textAttribute($0, "AXARIACurrent") == "page" && classes($0).contains("sand-agent-item")
              }) else { return nil }
        let id = textAttribute(row, "AXDOMIdentifier")
        guard !id.isEmpty else { return nil }
        let chat = Chat(field: field, form: form, pane: pane, row: row, window: window, rowID: id, name: name)
        return selected(chat) ? chat : nil
    }

    private func placeholderMatches(_ field: AXUIElement, name: String) -> Bool {
        let placeholder = textAttribute(field, kAXPlaceholderValueAttribute)
        // Grok removes the placeholder when a draft is present.
        return placeholder == "Message " + name || (placeholder.isEmpty && !empty(textAttribute(field, kAXValueAttribute)))
    }

    private func selected(_ chat: Chat) -> Bool {
        guard textAttribute(chat.row, "AXARIACurrent") == "page",
              textAttribute(chat.row, "AXDOMIdentifier") == chat.rowID,
              textAttribute(chat.pane, kAXTitleAttribute) == chat.name,
              placeholderMatches(chat.field, name: chat.name) else { return false }
        let label = textAttribute(chat.row, kAXTitleAttribute)
        let name = label.isEmpty ? textAttribute(chat.row, kAXDescriptionAttribute) : label
        return name == chat.name || name.hasPrefix(chat.name + ", ")
    }

    private func workingState(_ chat: Chat) -> Bool? {
        let title = textAttribute(chat.row, kAXTitleAttribute)
        let label = title.isEmpty ? textAttribute(chat.row, kAXDescriptionAttribute) : title
        if label == chat.name { return false }
        guard label.hasPrefix(chat.name + ", ") else { return nil }
        let flags = label.dropFirst(chat.name.count + 2).components(separatedBy: ", ")
        if flags.contains("Working") { return true }
        guard flags.allSatisfy({ ["Main Bot", "Unread activity"].contains($0) }) else { return nil }
        return false
    }

    private func button(in chat: Chat, named name: String) -> AXUIElement? {
        descendant(chat.form, depth: 6, where: { el in
            guard classes(el).contains("sand-prompt-send") && textAttribute(el, kAXRoleAttribute) == "AXButton" else { return false }
            return textAttribute(el, kAXDescriptionAttribute) == name || textAttribute(el, kAXTitleAttribute) == name
        })
    }

    private func isPrivate(_ chat: Chat) -> Bool {
        if trustedChat?.matches(chat) == true { return true }
        // Grok displays Start voice chat only in direct bot conversations.
        guard button(in: chat, named: "Start voice chat") != nil else { return false }
        trustedChat = chat
        return true
    }

    private func plainDraft(_ draft: String, in chat: Chat) -> Bool {
        guard !draft.contains("\u{fffc}"), draft.range(of: #"(?:^|\s)@"#, options: .regularExpression) == nil, !draft.hasPrefix("/"),
              let shell = elementAttribute(chat.field, kAXParentAttribute),
              children(chat.form).count == 1 else { return false }
        // Replies, attached files, mentions and cards are structured data.
        // A pristine prompt shell contains just the editor and action row.
        let parts = children(shell)
        guard parts.count == 2, parts.contains(where: { CFEqual($0, chat.field) }),
              let actions = parts.first(where: { classes($0).contains("sand-prompt-actions-row") }),
              children(actions).allSatisfy({ child in
                  !Set(classes(child)).isDisjoint(with: ["sand-prompt-attach", "sand-prompt-mic", "sand-prompt-send"])
              }) else { return false }
        var range = CFRange(location: 0, length: draft.utf16.count)
        guard let axRange = AXValueCreate(.cfRange, &range) else { return false }
        var result: CFTypeRef?
        guard AXUIElementCopyParameterizedAttributeValue(chat.field, kAXAttributedStringForRangeParameterizedAttribute as CFString, axRange, &result) == .success,
              let rich = result as? NSAttributedString, rich.string == draft else { return false }
        var plain = true
        rich.enumerateAttributes(in: NSRange(location: 0, length: rich.length)) { attrs, _, stop in
            for (k, value) in attrs {
                let key = k.rawValue
                if key == "AXFont", let font = value as? [String: Any] {
                    let name = ((font["AXFontName"] as? String) ?? "").lowercased()
                    if name.contains("italic") || name.contains("bold") || name.contains("mono") { plain = false }
                }
                if ["AXLink", "NSLink", "AXAttachment", "NSAttachment", "AXStrikethrough", "AXUnderline", "AXSuperscript"].contains(key) { plain = false }
            }
            if !plain { stop.pointee = true }
        }
        return plain
    }

    // ProseMirror's empty paragraph appears in AX as one line feed.
    private func empty(_ value: String) -> Bool { value.isEmpty || value == "\n" }

    private func replace(_ field: AXUIElement, with text: String, expected: String) -> Bool {
        guard let current = attribute(field, kAXValueAttribute) as? String, current == expected else { return false }
        // Chromium's selected-text setter can acknowledge a selection while
        // leaving ProseMirror's content intact. The value setter updates both
        // the editor and the native Send control.
        return AXUIElementSetAttributeValue(field, kAXValueAttribute as CFString, text as CFString) == .success
    }

    private func poll() {
        guard let field = elementAttribute(app, kAXFocusedUIElementAttribute), isPrompt(field),
              let current = currentChat(for: field), isPrivate(current) else {
            focusedPrivateChat = nil
            return
        }
        if let previous = focusedPrivateChat, !previous.matches(current) { recentlyWorkingUntil = .distantPast }
        focusedPrivateChat = current
        if workingState(current) == true { recentlyWorkingUntil = Date().addingTimeInterval(1.6) }
        if queue.isEmpty {
            if !notice.isEmpty && Date().timeIntervalSince(noticeAt) > 15 { show("") }
            return
        }
        guard let entry = queue.first, !entry.paused else { return }
        let chat = entry.chat
        guard let window = elementAttribute(app, kAXFocusedWindowAttribute), CFEqual(window, chat.window),
              CFEqual(field, chat.field), selected(chat),
              current.matches(chat) else {
            entry.paused = true
            show("Chat changed. Queued text is retained in this menu.")
            return
        }
        if let last = awaitingBusy, last.matches(chat) {
            if workingState(chat) == true { awaitingBusy = nil }
            else if Date().timeIntervalSince(sentAt) > 12 {
                entry.paused = true
                show("Delivery of the last turn is unconfirmed. The next message is held.")
            }
            return
        }
        guard let existing = attribute(field, kAXValueAttribute) as? String else { return }
        switch entry.phase {
        case .clearing:
            if empty(existing) {
                entry.phase = .waiting
            } else if existing != entry.text || Date().timeIntervalSince(entry.editedAt) > 3 {
                entry.paused = true
                show("Grok did not confirm clearing the draft. The queue retains a copy.")
            }
        case .waiting:
            guard Date() >= recentlyWorkingUntil, workingState(chat) == false, empty(existing) else { return }
            guard button(in: chat, named: "Start voice chat") != nil,
                  replace(field, with: entry.text, expected: existing) else { return }
            entry.editedAt = Date()
            entry.phase = .inserted
        case .inserted:
            if empty(existing) && Date().timeIntervalSince(entry.editedAt) <= 3 { return }
            guard workingState(chat) == false, existing == entry.text,
                  plainDraft(entry.text, in: chat) else {
                entry.paused = true
                show("The composer changed. Queued text is retained in this menu.")
                return
            }
            guard let send = button(in: chat, named: "Send message"),
                  (attribute(send, kAXEnabledAttribute) as? Bool) == true,
                  selected(chat), textAttribute(field, kAXValueAttribute) == entry.text, workingState(chat) == false else { return }
            entry.phase = .submitted
            entry.pressedAt = Date()
            if AXUIElementPerformAction(send, kAXPressAction as CFString) != .success {
                entry.paused = true
                show("Grok did not confirm Send. The text is retained.")
            }
        case .submitted:
            if empty(existing) {
                queue.removeFirst()
                removeSaved(entry.saved)
                awaitingBusy = workingState(chat) == true ? nil : chat
                sentAt = Date()
                show("")
            } else if Date().timeIntervalSince(entry.pressedAt) > 3 {
                entry.paused = true
                show("Send is unconfirmed. Check the chat before sending again.")
            }
        }
    }

    private func show(_ message: String) {
        notice = message
        noticeAt = Date()
        if queue.isEmpty && recovered.isEmpty && notice.isEmpty {
            if let status { NSStatusBar.system.removeStatusItem(status) }
            status = nil
            return
        }
        let item = status ?? NSStatusBar.system.statusItem(withLength: NSStatusItem.variableLength)
        status = item
        let count = queue.count + recovered.count
        item.button?.title = count == 0 ? "Grok draft" : "Grok · \(count) held"
        item.button?.toolTip = notice.isEmpty ? "Grok Bot follow-ups" : notice
        let menu = NSMenu()
        if !notice.isEmpty { menu.addItem(withTitle: notice, action: nil, keyEquivalent: "") }
        for entry in queue {
            let name = entry.text.prefix(44).replacingOccurrences(of: "\n", with: " ")
            let copy = menu.addItem(withTitle: "Copy for \(entry.chat.name): \(name)", action: #selector(copyMessage(_:)), keyEquivalent: "")
            copy.target = self
            copy.representedObject = entry
        }
        if let first = queue.first {
            let remove = menu.addItem(withTitle: "Copy and remove first message", action: #selector(copyAndRemove(_:)), keyEquivalent: "")
            remove.target = self
            remove.representedObject = first
        }
        for saved in recovered {
            let recover = menu.addItem(withTitle: "Copy and remove recovered message for " + saved.name, action: #selector(copyRecovery(_:)), keyEquivalent: "")
            recover.target = self
            recover.representedObject = saved.id as NSUUID
        }
        item.menu = menu
    }

    @objc private func copyMessage(_ sender: NSMenuItem) {
        guard let entry = sender.representedObject as? Pending else { return }
        NSPasteboard.general.clearContents()
        NSPasteboard.general.setString(entry.text, forType: .string)
    }

    @objc private func copyAndRemove(_ sender: NSMenuItem) {
        guard let entry = sender.representedObject as? Pending, queue.first === entry else { return }
        NSPasteboard.general.clearContents()
        guard NSPasteboard.general.setString(entry.text, forType: .string) else { return }
        removeSaved(entry.saved)
        queue.removeFirst()
        show("")
    }
    @objc private func copyRecovery(_ sender: NSMenuItem) {
        guard let id = sender.representedObject as? UUID, let index = recovered.firstIndex(where: { $0.id == id }) else { return }
        let saved = recovered[index]
        NSPasteboard.general.clearContents()
        guard NSPasteboard.general.setString(saved.text, forType: .string) else { return }
        removeSaved(saved)
        recovered.remove(at: index)
        show("")
    }

}
