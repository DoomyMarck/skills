---
name: retro
description: "Weekly retrospective on merged PRs: propose automated checks, reviewer rules and deletions. User- or routine-invoked."
disable-model-invocation: true
origin: https://github.com/mattpocock/skills/tree/main/skills/engineering/retro (v1.3.1)
---

# retro

A weekly retrospective on what merged. It turns repeated review findings and rework into deterministic checks, a few reviewer rules, and deletions. It proposes only: nothing changes until the owner picks candidates.

## Project config

Read `.claude/skill-config/retro.md` before anything else. If it is missing, ask the user for these values (offer the defaults), write the file, then continue.

| Key | Meaning | Default |
|---|---|---|
| `owner` | Who picks candidates | the user |
| `review_marker` | Marker that identifies automated review comments on PRs | none |
| `review_commits` | `git log --grep` pattern of reviewer fix commits | `refactor(review)` |
| `rules_file` | File that holds reviewer rules (judgement calls) | `CODING_STANDARDS.md` |
| `steering_files` | Files that steer agents (navigation and process) | `CLAUDE.md` |
| `budget` | Size limits for those files and the check that enforces them | none |
| `issue_label` | Label of the retro issue | `retro` |
| `ready_label` | Label for chosen candidates turned into issues | `ready` |

## Rules

1. **Inputs** (one week, default the last 7 days):
   - merged PRs: `gh pr list --state merged --search "merged:>=<date>" --json number,title,body,files`;
   - their automated review comments (`review_marker`);
   - reviewer fix commits on the main branch: `git log --since=<date> --grep "<review_commits>"`;
   - red CI runs, issues sent back or reopened, the owner's comments on PRs and issues;
   - local session logs under `~/.claude/projects/` when available.
2. **Every candidate must cite** a PR, commit or comment. Drop any candidate you cannot trace.
3. **Categories**: automated checks; reviewer rules in `rules_file`; navigation pointers; moving steering out of `steering_files`; tool economy; no-ops; information access.
4. **Mechanical becomes a check, always.** A fixed pattern (banned API, import shape, file location, a test shape) becomes a deterministic check (lint rule, script in CI), never a sentence. Only judgement calls become rules in `rules_file`. If a check exists but is not wired, the finding is "wire it".
5. **Deletions are mandatory.** Every retro also proposes removals: no-op lines in steering files or skills, rules that did not fire in 4 weeks, checks that fire on good code.
6. **Budget.** Steering files are for navigation and process; a new line there needs a line removed. Respect `budget` if set.
7. **Output**: one GitHub issue `chore(retro): week of <YYYY-MM-DD>` with `issue_label`, candidates ordered by severity, each with category, evidence link, proposed fix (check / rule / pointer / deletion) and size (S/M/L). **It proposes only**: nothing changes until `owner` picks candidates; the chosen ones become issues with `ready_label`.
