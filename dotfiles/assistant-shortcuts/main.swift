import AppKit
import ApplicationServices

enum Client: String, CaseIterable {
    case claude = "com.anthropic.claudefordesktop"
    case antigravity = "com.google.antigravity"
    case grok = "com.anysphere.sand"
    case gemini = "com.google.GeminiMacOS"

    func accepts(_ name: String) -> Bool {
        switch self {
        case .claude: return ClaudeChat.accepts(name)
        case .antigravity: return name == "Message input"
        case .grok, .gemini: return false  // Their adapters validate the composer.
        }
    }
}

let chordFlags: CGEventFlags = [.maskCommand, .maskControl, .maskAlternate, .maskShift, .maskSecondaryFn]

func antigravityShortcut(_ flags: CGEventFlags) -> CGEventFlags? {
    let chord = flags.intersection(chordFlags)
    guard chord == .maskCommand || chord == .maskControl else { return nil }
    return flags.subtracting(chordFlags).union(.maskAlternate)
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

final class ComposerTap {
    let client: Client
    let app: AXUIElement
    let pid: pid_t
    let grokQueue: GrokQueue?
    let claudeChat = ClaudeChat()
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

    func apply(to event: CGEvent) -> Bool {
        let key = event.getIntegerValueField(.keyboardEventKeycode)
        guard key == 36 || key == 76 else { return false }
        let chord = event.flags.intersection(chordFlags)
        guard chord == .maskCommand || chord == .maskControl || (chord == [] && client == .claude) else { return false }
        guard let focus = elementAttribute(app, kAXFocusedUIElementAttribute),
              textAttribute(focus, kAXRoleAttribute) == "AXTextArea",
              [kAXTitleAttribute, kAXDescriptionAttribute].contains(where: { client.accepts(textAttribute(focus, $0)) })
        else { return false }
        if client == .claude {
            return claudeChat.handle(app: app, composer: focus, event: event, pid: pid)
        }
        if client == .antigravity, let flags = antigravityShortcut(event.flags) {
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
    for chord: CGEventFlags in [[], .maskShift, .maskAlternate, [.maskShift, .maskCommand], [.maskCommand, .maskControl]] {
        precondition(antigravityShortcut(chord) == nil)
    }
    for chord: CGEventFlags in [.maskCommand, .maskControl] {
        precondition(antigravityShortcut(chord) == .maskAlternate)
    }
    for label in ["Prompt", "Write your prompt to Claude", "Write your reply to Claude"] {
        precondition(Client.claude.accepts(label))
    }
    precondition(!Client.claude.accepts("Search"))
    GeminiSteer.selfTest()
    print("Passed shortcut and Gemini queue-selection checks.")
} else {
    _ = NSApplication.shared
    NSApp.setActivationPolicy(.accessory)
    Shortcuts().run()
}
