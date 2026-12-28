import Foundation

@main
struct CallerInputTests {
    static func main() {
        let valid = ReleaseCodeIdentity(identifier: "test.fixture-writer", team: "EXAMPLE012")
        precondition(valid != nil)
        for identifier in ["", "plain", "test..writer", ".writer", "test.writer.",
                           "test.writer\" or true", "test.é", String(repeating: "a", count: 254) + ".b"] {
            precondition(ReleaseCodeIdentity(identifier: identifier, team: "EXAMPLE012") == nil)
        }
        for team in ["", "EXAMPLE01", "EXAMPLE0012", "example012", "EXAMP\"E012", "EXÄMPLE12"] {
            precondition(ReleaseCodeIdentity(identifier: "test.fixture-writer", team: team) == nil)
        }
        let outcomes = [
            ("assess", "eligible-for-preparation"),
            ("inspect", "eligible"),
            ("execute", "accepted"),
            ("verify", "verified-for-handoff"),
        ]
        for (verb, expected) in outcomes {
            check(verb, backendReplies: [expected], expected: expected, calls: 1)
            check(verb, backendReplies: ["held"], expected: "held", calls: 1)
            check(verb, backendReplies: [expected, "held"], expected: expected, calls: 1)
            for (otherVerb, wrongOutcome) in outcomes where otherVerb != verb {
                check(verb, backendReplies: [wrongOutcome], expected: "held", calls: 1)
                check(verb, backendReplies: [wrongOutcome, expected], expected: "held", calls: 1)
            }
        }
        check("execute --force", backendReplies: ["accepted"], expected: "held", calls: 0)
        print("15 release identity checks and 37 verb/reply checks passed")
    }

    static func check(_ verb: String, backendReplies: [String], expected: String, calls: Int) {
        let backend = DisposableWriter(backendReplies)
        let gate = VerbOnlyWriter(backend)
        var replies: [String] = []
        gate.linkedAcceptance(verb) { replies.append($0) }
        precondition(replies == [expected] && backend.called == calls)
    }
}

private final class DisposableWriter: NSObject, MacLinkedCaller {
    private let responses: [String]
    var called = 0

    init(_ responses: [String]) { self.responses = responses }

    func linkedAcceptance(_ verb: String, reply: @escaping (String) -> Void) {
        called += 1
        for response in responses {
            reply(response)
        }
    }
}
