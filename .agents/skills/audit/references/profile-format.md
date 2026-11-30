# Audit profile format

An audit profile is a short Markdown file kept in the repository it describes, named `audit-profile.md`. It lists the checks that cannot be discovered reliably from the repository's instructions alone. Keep it to what an audit must run or compare; policy stays in `AGENTS.md`.

```markdown
# Audit profile: <repository name>

Root: <absolute or repo-relative root>

## Validators

Commands that are safe to run during an audit. Give the exact read-only invocation.

| Command | Checks | Read-only because |
|---|---|---|
| `python3 scripts/lint.py --no-write` | link and tag integrity | `--no-write` suppresses the tracked report |

## Invariants

Rules that must hold, each phrased so a search or count can test it.

- <rule> (source: <file and section that states it>)

## Drift checks

Pairs of things that must agree.

- <documented value or list> against <live value or folder>

## Out of scope

Paths or checks an audit of this repository skips, with the reason.
```

Write an invariant as something observable. "Email drafts live only under `inbox/messages/`" can be tested; "keep the inbox tidy" cannot. Point each invariant at the file that owns the rule, so a changed rule is updated in one place and the profile entry is corrected to match.

Add an entry only after it has been run once against the repository and produced a result someone could act on. An entry that has never run is a guess about what can be tested; a first audit of a profile carried over untested typically cannot ground many of its checks.

## Worked example

A small notes repository might use:

```markdown
# Audit profile: field-notes

Root: .

## Validators

| Command | Checks | Read-only because |
|---|---|---|
| `python3 scripts/check_links.py --no-write` | broken internal links | `--no-write` skips the tracked report |

## Invariants

- Drafts of outgoing email live only under `inbox/messages/` (source: AGENTS.md, "Destinations").
- No file under `archive/` is linked from `STATE.md` (source: AGENTS.md, "Archiving").

## Drift checks

- The scripts listed in `docs/scripts.md` against the files in `scripts/`.
- The open-gate count in `STATE.md` against the gates listed in the latest handoff.

## Out of scope

- `raw/`: third-party data, never edited and never linted.
```
