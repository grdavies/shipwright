import Foundation

/// The protected endpoint accepts verbs only. It resolves exact inputs itself.
@objc public protocol MacLinkedCaller {
    func linkedAcceptance(_ verb: String, reply: @escaping (String) -> Void)
}

/// Inputs are provisioned by the release, never decoded from a caller message.
public struct ReleaseCodeIdentity {
    fileprivate let requirement: String

    public init?(identifier: String, team: String) {
        let identifierParts = identifier.split(separator: ".", omittingEmptySubsequences: false)
        guard identifier.utf8.count <= 255, identifierParts.count >= 2,
              identifierParts.allSatisfy({ part in
                  !part.isEmpty && part.utf8.allSatisfy { byte in
                      (65...90).contains(byte) || (97...122).contains(byte)
                          || (48...57).contains(byte) || byte == 45
                  }
              }),
              team.utf8.count == 10,
              team.utf8.allSatisfy({ (65...90).contains($0) || (48...57).contains($0) })
        else { return nil }
        requirement = #"anchor apple generic and identifier "\#(identifier)" and certificate leaf[subject.OU] = "\#(team)""#
    }
}

/// This surface is for the release caller, separate from the owner UI.
/// Both requirements must be provisioned with the qualified release.
@available(macOS 13, *)
public final class LinkedCallerGate: NSObject, NSXPCListenerDelegate {
    private let writerUID: uid_t
    private let callerUID: uid_t
    private let callerRequirement: String
    private let writer: MacLinkedCaller

    public init?(writerUID: uid_t, callerUID: uid_t, callerIdentity: ReleaseCodeIdentity,
                 writer: MacLinkedCaller) {
        guard writerUID != 0, callerUID != 0, writerUID != callerUID else { return nil }
        self.writerUID = writerUID
        self.callerUID = callerUID
        self.callerRequirement = callerIdentity.requirement
        self.writer = writer
    }

    public func listener(_ listener: NSXPCListener,
                         shouldAcceptNewConnection connection: NSXPCConnection) -> Bool {
        guard geteuid() == writerUID else { return false }
        connection.setCodeSigningRequirement(callerRequirement)
        guard connection.processIdentifier > 0,
              connection.effectiveUserIdentifier == callerUID
        else { return false }
        connection.exportedInterface = NSXPCInterface(with: MacLinkedCaller.self)
        connection.exportedObject = VerbOnlyWriter(writer)
        connection.resume()
        return true
    }

    /// The client pins the release writer before any proxy is exposed.
    /// The protected release supplies the connection and its code requirement.
    public static func configureClient(_ connection: NSXPCConnection,
                                       writerIdentity: ReleaseCodeIdentity) {
        connection.setCodeSigningRequirement(writerIdentity.requirement)
        connection.remoteObjectInterface = NSXPCInterface(with: MacLinkedCaller.self)
    }
}

final class VerbOnlyWriter: NSObject, MacLinkedCaller {
    private let writer: MacLinkedCaller

    init(_ writer: MacLinkedCaller) { self.writer = writer }

    func linkedAcceptance(_ verb: String, reply: @escaping (String) -> Void) {
        guard ["assess", "inspect", "execute", "verify"].contains(verb) else {
            reply("held")
            return
        }
        let once = ReplyGate(reply)
        writer.linkedAcceptance(verb) { outcome in
            let expected = [
                "assess": "eligible-for-preparation", "inspect": "eligible",
                "execute": "accepted", "verify": "verified-for-handoff"
            ]
            once.send(outcome == expected[verb] ? outcome : "held")
        }
    }
}

private final class ReplyGate {
    private let lock = NSLock()
    private var reply: ((String) -> Void)?

    init(_ reply: @escaping (String) -> Void) { self.reply = reply }

    func send(_ outcome: String) {
        lock.lock()
        let callback = reply
        reply = nil
        lock.unlock()
        callback?(outcome)
    }
}
