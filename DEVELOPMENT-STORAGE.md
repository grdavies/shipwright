# Shipwright source development storage

This source-only helper manages **new disposable development output**, separately
from delivery state, frozen evidence, Git worktrees, installed plugins, application
data and other projects. It uses Python's standard library and the existing
vendored pytest and zipapp builder. It does not install another environment.

## Configure once per repository family

Choose a new, empty project directory on an already mounted external volume.
Its parent must exist. Run from the source checkout:

```sh
python3 scripts/test/dev_storage.py configure --mount "$EXTERNAL_VOLUME" --root "$NEW_SHIPWRIGHT_STORAGE_ROOT"
python3 scripts/test/dev_storage.py check
```

The helper records the actual mounted volume UUID in the gitignored
`.shipwright/dev-storage.json` of the primary checkout, discovered using
`git rev-parse --git-common-dir`. Linked checkouts share this setting while keeping
individual run outputs isolated. `SHIPWRIGHT_STORAGE_CONFIG` or the helper's
`--config PATH` selects another local configuration; explicit missing configuration
fails closed. Do not commit workstation paths or UUIDs. The project identity is
`shipwright-source`, independent of branches or worktree names.

Configuration and root creation are exclusive: an existing root is never adopted.
The new root is mode 0700 and metadata is mode 0600. On macOS, UUID verification
uses `diskutil`; on Linux it uses `findmnt`. Missing mounts, mismatched UUIDs,
symlinked paths, unverifiable identity and inadequate space stop the command.
There is no internal-disk fallback and no missing mountpoint creation. A sandbox
must allow the platform's read-only volume probe and writes to the configured root.

## Development commands

```sh
# Capacity check only; stdlib and vendored test runner need no per-worktree install.
python3 scripts/test/dev.py setup

# Focused storage tests by default, or explicit existing test scope.
python3 scripts/test/dev.py test
python3 scripts/test/dev.py test -- scripts/unit_tests/meta -q

# Actual existing zipapp builder, isolated output; no installed-runtime replacement.
python3 scripts/test/dev.py build

# Same packaging command, explicitly protected retained artifact.
python3 scripts/test/dev.py release

# Custom FOREGROUND command; {output} is replaced in individual argv values.
python3 scripts/test/dev_storage.py run --category diagnostics --preserve -- python3 my_check.py
python3 scripts/test/dev_storage.py run --category build --expected-bytes 2147483648 -- python3 my_builder.py --out '{output}'
```

When local storage is configured, the existing `scripts/test/run_pytest.py` entry
also uses the managed lifecycle automatically. CI without local configuration
keeps its existing behavior. Do not pass a conflicting `--basetemp`; managed
pytest gets its own base temp and cache directory. Native scanner trust fixtures require
owner-only write permissions on their temporary path and every ancestor,
including the mount directory used by managed tests. The generated plugin source
trees remain at their required canonical repository locations: the usual
`python3 -m sw generate --all` and full ship/build-chain gates are unchanged.
These development packages are not evidence of production release acceptance.

Every run has `<root>/<run-id>/tmp`, `output`, and `diagnostics` directories.
Its ownership record includes project, category, canonical location, reservation,
start/completion, result, retention and protection. `run` reports the location,
state and logical size on completion. The log is `diagnostics/command.log`.
Commands inherit only process-scoped temp/cache settings; HOME and Codex state
are unchanged. Download caches are shared only within this project's
`<root>/cache/pip` and `cache/uv`, using those tools' supported environment
variables. They are measured and budgeted, but never automatically pruned.

Do not launch background daemons through `run`. The wrapper retains a lease
inherited by its child and refuses normal completion when its process group or
output remains open. A forced wrapper kill leaves a nonterminal ownership record,
which cleanup preserves even after the lease disappears. This is cooperative
lifecycle management, not a sandbox against a malicious same-user process.
Commands must use the supplied output directory; arbitrary programs can still
write hard-coded paths elsewhere. Do not use this helper to register production
data, live databases, source checkouts or historical recovery evidence.

## Reporting and cleanup

```sh
python3 scripts/test/dev_storage.py report
python3 scripts/test/dev_storage.py check
python3 scripts/test/dev_storage.py cleanup                 # dry run
python3 scripts/test/dev_storage.py cleanup --apply --run RUN_ID
python3 scripts/test/dev_storage.py cleanup --apply         # all eligible managed runs
python3 scripts/test/dev_storage.py stale --limit 50         # inspect, never retire automatically
python3 scripts/test/dev_storage.py protect RUN_ID
```

Reporting includes exact paths, logical and allocated bytes, available volume
space, active leases, preservation reasons and estimated eligible allocation.
Allocated bytes are filesystem accounting, not guaranteed reclaimable space on
APFS (snapshots, clones and shared extents can change actual recovery).

Cleanup requires a matching root registry entry, unchanged device/inode custody,
valid ownership, a successful or failed completion receipt, expired retention,
no active lease, no protection and no latest-result retention. Dry-run does not
write metadata. Apply rechecks these conditions and volume identity while holding
the common metadata lock and the individual run lease. Descriptor-relative
deletion never follows symlinks. Links contained inside the same run can be
unlinked; external links, hard links, nested mounts, Git metadata and special
files preserve the run. Other directories and unregistered marker files provide
no deletion authority.

Stale inspection is bounded by `max_runs` and its display limit. A nonterminal
record with no lease means **interrupted/uncertain**, not safely abandoned. An old
PID or timestamp cannot retire it. Review the originating command and evidence;
there is deliberately no force-retire or metadata-rewrite shortcut. A partial
cleanup failure also remains uncertain and requires review. Protected release
artifacts have no automatic expiry. Explicit protection is one-way in this CLI;
release disposal requires a separately reviewed decision.

Git checkouts remain a separate lifecycle: provision/register them with the
existing Shipwright worktree workflow and review the existing `scripts/cleanup.py`
dry-run before its supported removal operation. Preserve unique commits, dirty,
untracked and ignored state, and active agents. Never put checkouts under generic
artifact cleanup or use `git worktree remove --force`. No `.worktreeinclude` file
was present during implementation; if added, copy only narrowly required inputs,
never dependency environments, generated outputs or storage roots.

## Default policy and limits

| Setting | Default | Reason |
| --- | --- | --- |
| Completed scratch retention | 7 days | Review window across retries |
| Latest success and latest failure | One of each per category | Preserve usable artifact and diagnostic evidence |
| Protected/release/interrupted output | Until explicit review | Age cannot override custody or preservation |
| Project admission budget | 20 GiB | Above measured ~1.3 GiB source checkout and ~64 MiB package trees; bounds future managed growth |
| Free-space floor | 5 GiB plus reservation | Leave shared filesystem headroom |
| Default operation reservation | 1 GiB | Headroom for focused tests and zipapp staging |
| Diagnostic log | First 8 MiB per run | Bound capture; excess output is drained and discarded |
| Maximum registered runs | 1,000 | Bounded inventory; refuse admission until reviewed cleanup |

Edit only the local configuration's numeric `policy` fields to adjust these
limits. All values must be positive integers. Increased retention preserves old
records; reducing it cannot shorten the retention recorded at creation.
Admission counts existing managed logical bytes, shared caches, and conservative
reservations for unfinished runs. It never deletes automatically to make space.
The wrapper samples run usage during execution and preserves an interrupted run
if it exceeds its reservation. These are admission and sampled safeguards, not
filesystem quotas: fast writers may overshoot between samples, external writers
can consume shared free space, and output outside the root is not controlled.
Recheck and size explicit reservations before large workloads. Caches cannot grow
indefinitely across admitted operations because they count toward the project
budget; shared cache pruning remains an explicit operator action.

## Codex shared settings

The documented location is **Settings > Worktrees**: a retention target of **5**
and a dedicated external **Worktree root** are reasonable proposed values. Do not
reduce retention until all affected projects' worktrees have been reviewed: the
setting can trigger automatic deletion. Changing the root does not establish
migration of existing trees. No shared setting, private app database, cache
pruning, HOME relocation or Codex-state relocation is part of this implementation.

The installed app's connector exposes worktree create/archive/restore operations,
but no supported worktree-settings setter. Apply these settings through the app
only after that cross-project review. Local-environment setup can use
`python3 scripts/test/dev.py setup`; test/build actions can use the commands above.
Avoid per-worktree dependency downloads when the vendored runner suffices.

References: [official worktrees guide](https://learn.chatgpt.com/docs/environments/git-worktrees)
and [local environments guide](https://learn.chatgpt.com/docs/environments/local-environment).

## Verification

`python3 scripts/test/dev.py test` uses synthetic temporary directories, including
synthetic volume probes; deletion tests never target real development output.
The suite covers lifecycle, ownership, latest/protected retention, path escapes,
volume failure, active cross-process locks, budgets, bounded logs and repeat
cleanup. Tests live outside the unit-test directory's repository-rewriting
automatic fixtures. Source-only scripts under `scripts/test/` are excluded from
runtime packaging by the existing emitter rules.
