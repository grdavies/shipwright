# Qualifying a reviewed outgoing range

This is a proposed release contract. The shipped range pin is empty. Existing
version 1 catalogs, detectors, command scopes, trust checks and denials stay in
force. Nothing in this change adds a reviewed occurrence to a release.

Use a new snapshot for a different revision of an already reviewed file.
Archive the predecessor unchanged. Never combine record sets from different
revisions. Obtain an independent source and provenance assessment and a separate
owner disposition for each exact match. Reject indeterminate or genuine sensitive
data. Keep source values, diagnostic logs and decision records private.

The existing archive member name stays stable. Its inner schema version 2 adds
one required object, `range`, beside `schemaVersion` and `records`. It binds
`repoId`, `objectFormat`, full `base` and `target` commit IDs, raw outgoing
`patchSha256`, archived `predecessorSha256` and adopted `policySha256`. Each
entry retains all thirteen identity fields, its content-derived ID and review
metadata. Use a unique review digest and distinct owner attestation digest
for each record. Each path must have only one source version. An unsupported
family, stale path or unused record cannot borrow another record's disposition.

For a future release, independently verify all source identities, both evidence
records per occurrence, policy, predecessor, endpoints and the raw complete
patch. Review and pin the SHA-256 of the exact catalog bytes in the scanner
release source. The pin commits to the whole finite set. An operator cannot
supply it through configuration. Review the resulting archive and obtain
separate enrollment approval for the exact archive and catalog. A digest
identifies bytes. It cannot establish the validity of the underlying evidence.

Run the original complete scan first. Retain its findings. The only application
path is committed pre-push selection after independent archive, enrollment and
source verification. A different range, a different patch or a missing
approved identity yields no range matches. Every unmatched detection still
blocks. Finish with a complete native pre-push result on the selected range.
An offline projection, a catalog parse or a successful unit test cannot replace
that result. File and standard input checks keep their existing behavior.
