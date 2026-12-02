import AppKit
import ApplicationServices

enum Client: String, CaseIterable {
    case claude = "com.anthropic.claudefordesktop"
    case antigravity = "com.google.antigravity"
    case grok = "com.anysphere.sand"
    case gemini = "com.google.GeminiMacOS"

    func accepts(_ name: String) -> Bool {
        switch self {
        case .claude: return name == "Write your prompt to Claude"
        case .antigravity: return name == "Message input"
        case .grok, .gemini: return false  // Their adapters validate the composer.
        }
    }
}

let chordFlags: CGEventFlags = [.maskCommand, .maskControl, .maskAlternate, .maskShift, .maskSecondaryFn]

func translated(_ flags: CGEventFlags, for client: Client, responding: Bool) -> CGEventFlags? {
    let chord = flags.intersection(chordFlags)
    if chord == [] && client == .claude && responding { return flags.union(.maskCommand) }
    guard chord == .maskCommand || chord == .maskControl else { return nil }
    let plain = flags.subtracting(chordFlags)
    switch client {
    case .claude: return responding ? plain : nil
    case .antigravity: return plain.union(.maskAlternate)
    case .grok, .gemini: return nil
    }
}

func attribute(_ element: AXUIElement, _ key: String) -> CFTypeRef? {
    var value: CFTypeRef?
    return AXUIElementCopyAttributeValue(element, key as CFString, &value) == .success ? value : nil
}

func elementAttribute(_ element: AXUIElement, _ key: String) -> AXUIElement? {
    guard let value = attribute(element, key), CFGetTypeID(value) == AXUIElementGetTypeID() else { return nil }
    return (value as! AXUIElement)
}

func textAttribute(_ element: AXUIElement, _ key: String) -> String {
    attribute(element, key) as? String ?? ""
}

// Chromium wraps the last message in several unnamed accessibility groups.
func lastMessageIsStreaming(_ chat: AXUIElement) -> Bool {
    var element = chat
    for _ in 0..<6 {
        var count: CFIndex = 0
        let children = kAXChildrenAttribute as CFString
        guard AXUIElementGetAttributeValueCount(element, children, &count) == .success, count > 0 else { break }
        var tail: CFArray?
        guard AXUIElementCopyAttributeValues(element, children, count - 1, 1, &tail) == .success,
              let last = (tail as? [AXUIElement])?.first,
              textAttribute(last, kAXRoleAttribute) == "AXGroup" else { break }
        if textAttribute(last, kAXDescriptionAttribute) == "Currently streaming message" { return true }
        element = last
    }
    return false
}

// Inspect only adjacent controls and the structural marker on the last message.
func claudeIsResponding(_ composer: AXUIElement) -> Bool {
    var child = composer
    for _ in 0..<12 {
        guard let parent = elementAttribute(child, kAXParentAttribute) else { break }
        let role = textAttribute(parent, kAXRoleAttribute)
        if role == "AXWebArea" || role == "AXWindow" { break }
        for sibling in attribute(parent, kAXChildrenAttribute) as? [AXUIElement] ?? [] where !CFEqual(sibling, child) {
            switch textAttribute(sibling, kAXRoleAttribute) {
            case "AXGroup":
                if textAttribute(sibling, kAXTitleAttribute) == "Chat messages" && lastMessageIsStreaming(sibling) { return true }
            case "AXButton":
                if textAttribute(sibling, kAXTitleAttribute) == "Stop response" { return true }
            case "AXStaticText":
                if textAttribute(sibling, kAXValueAttribute) == "Claude is responding" { return true }
            default: break
            }
        }
        child = parent
    }
    return false
}

final class ComposerTap {
    let client: Client
    let app: AXUIElement
    let pid: pid_t
    let grokQueue: GrokQueue?
    let geminiSteer: GeminiSteer?
    var port: CFMachPort?
    var source: CFRunLoopSource?

    init(client: Client, pid: pid_t) {
        self.pid = pid
        self.client = client
        self.app = AXUIElementCreateApplication(pid)
        AXUIElementSetMessagingTimeout(app, 0.08)
        self.grokQueue = client == .grok ? GrokQueue(pid: pid, app: app) : nil
        self.geminiSteer = client == .gemini ? GeminiSteer() : nil
        let mask = CGEventMask(1) << CGEventType.keyDown.rawValue
        port = CGEvent.tapCreateForPid(pid: pid, place: .headInsertEventTap, options: .defaultTap,
            eventsOfInterest: mask, callback: { _, type, event, context in
                guard let context else { return .passUnretained(event) }
                let target = Unmanaged<ComposerTap>.fromOpaque(context).takeUnretainedValue()
                if type == .tapDisabledByTimeout || type == .tapDisabledByUserInput {
                    if let port = target.port { CGEvent.tapEnable(tap: port, enable: true) }
                } else if type == .keyDown {
                    if let queue = target.grokQueue {
                        if queue.handle(event) { return nil }
                    } else if let steer = target.geminiSteer {
                        if steer.handle(app: target.app, event: event) { return nil }
                    } else {
                        if target.apply(to: event) { return nil }
                    }
                }
                return .passUnretained(event)
            }, userInfo: Unmanaged.passUnretained(self).toOpaque())
        if let port {
            source = CFMachPortCreateRunLoopSource(nil, port, 0)
            CFRunLoopAddSource(CFRunLoopGetMain(), source, .commonModes)
            CGEvent.tapEnable(tap: port, enable: true)
        }
    }

    // A normal submit during generation creates a waiting user message in
    // the transcript. Its own Send now button interrupts the active reply.
    func sendWaitingMessage(_ composer: AXUIElement, draft: String) {
        func children(_ e: AXUIElement) -> [AXUIElement] {
            attribute(e, kAXChildrenAttribute) as? [AXUIElement] ?? []
        }
        var anchor = composer
        var transcript: AXUIElement?
        for _ in 0..<16 {
            guard let parent = elementAttribute(anchor, kAXParentAttribute) else { break }
            transcript = children(parent).first { textAttribute($0, kAXTitleAttribute) == "Chat messages" }
            if transcript != nil { break }
            anchor = parent
        }
        guard let transcript, let messages = children(transcript).last else { return }
        // Each child of the message list is a wrapper. Match the newly added
        // user message, never a Send now control on an older queued draft.
        let existing = children(messages)
        func promote(_ remaining: Int) {
            guard NSWorkspace.shared.frontmostApplication?.processIdentifier == pid,
                  let focus = elementAttribute(app, kAXFocusedUIElementAttribute),
                  CFEqual(focus, composer) else { return }
            for wrapper in children(messages).suffix(3) where !existing.contains(where: { CFEqual($0, wrapper) }) {
                var pending = [wrapper], parts: [String] = []
                var send: AXUIElement?
                var inspected = 0
                while let node = pending.popLast(), inspected < 180 {
                    inspected += 1
                    let role = textAttribute(node, kAXRoleAttribute)
                    if role == "AXHeading" { continue }
                    if role == "AXStaticText" { parts.append(textAttribute(node, kAXValueAttribute)) }
                    if role == "AXToolbar", textAttribute(node, kAXTitleAttribute) == "Send queued message" {
                        send = children(node).flatMap(children).first {
                            textAttribute($0, kAXRoleAttribute) == "AXButton" && textAttribute($0, kAXTitleAttribute) == "Send now"
                        }
                    }
                    if role != "AXToolbar" { pending.append(contentsOf: children(node).reversed()) }
                }
                let normalize: (String) -> String = { $0.split(whereSeparator: { $0.isWhitespace }).joined(separator: " ") }
                if let send, normalize(parts.joined(separator: " ")) == normalize(draft) {
                    AXUIElementPerformAction(send, kAXPressAction as CFString)
                    return
                }
            }
            if remaining > 0 {
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.08) { promote(remaining - 1) }
            }
        }
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.08) { promote(20) }
    }

    func apply(to event: CGEvent) -> Bool {
        let key = event.getIntegerValueField(.keyboardEventKeycode)
        guard key == 36 || key == 76 else { return false }
        let chord = event.flags.intersection(chordFlags)
        guard chord == .maskCommand || chord == .maskControl || (chord == [] && client == .claude) else { return false }
        guard let focus = elementAttribute(app, kAXFocusedUIElementAttribute),
              textAttribute(focus, kAXRoleAttribute) == "AXTextArea",
              [kAXTitleAttribute, kAXDescriptionAttribute].contains(where: { client.accepts(textAttribute(focus, $0)) })
        else { return false }
        let busy = client == .claude && claudeIsResponding(focus)
        if busy, chord == .maskCommand || chord == .maskControl {
            let draft = textAttribute(focus, kAXValueAttribute)
            if !draft.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty {
                if event.getIntegerValueField(.keyboardEventAutorepeat) != 0 { return true }
                sendWaitingMessage(focus, draft: draft)
            }
        }
        if let flags = translated(event.flags, for: client, responding: busy) {
            event.flags = flags
        }
        return false
    }

    deinit {
        if let source { CFRunLoopRemoveSource(CFRunLoopGetMain(), source, .commonModes) }
        if let port { CFMachPortInvalidate(port) }
    }
}

final class Shortcuts {
    var taps: [pid_t: ComposerTap] = [:]
    var observers: [NSObjectProtocol] = []
    func refresh() {
        guard AXIsProcessTrusted() else { taps.removeAll(); return }
        let apps = NSWorkspace.shared.runningApplications
        let running = Set(apps.map(\.processIdentifier))
        taps = taps.filter { running.contains($0.key) }
        for app in apps {
            guard let client = Client(rawValue: app.bundleIdentifier ?? ""), taps[app.processIdentifier] == nil else { continue }
            let tap = ComposerTap(client: client, pid: app.processIdentifier)
            if tap.port != nil { taps[app.processIdentifier] = tap }
        }
    }
    func run() {
        refresh()
        let center = NSWorkspace.shared.notificationCenter
        for name in [NSWorkspace.didLaunchApplicationNotification, NSWorkspace.didTerminateApplicationNotification] {
            observers.append(center.addObserver(forName: name, object: nil, queue: .main) { _ in self.refresh() })
        }
        // A permission change can arrive while the helper is already running.
        Timer.scheduledTimer(withTimeInterval: 5, repeats: true) { _ in self.refresh() }
        RunLoop.main.run()
    }
}

if CommandLine.arguments.contains("--self-test") {
    for client in Client.allCases {
        for busy in [false, true] {
            for blocked: CGEventFlags in [.maskShift, .maskAlternate, [.maskShift, .maskCommand], [.maskCommand, .maskControl]] {
                precondition(translated(blocked, for: client, responding: busy) == nil)
            }
            let bare = translated([], for: client, responding: busy)
            precondition(bare == (client == .claude && busy ? .maskCommand : nil))
            for chord: CGEventFlags in [.maskCommand, .maskControl] {
                let expected: CGEventFlags?
                switch client {
                case .claude: expected = busy ? [] : nil
                case .antigravity: expected = .maskAlternate
                case .grok, .gemini: expected = nil
                }
                precondition(translated(chord, for: client, responding: busy) == expected)
            }
        }
    }
    GeminiSteer.selfTest()
    print("Passed shortcut and Gemini queue-selection checks.")
} else {
    _ = NSApplication.shared
    NSApp.setActivationPolicy(.accessory)
    Shortcuts().run()
}
