---
name: pr
description: "Use when writing a PR body or deciding whether a PR may auto-merge."
origin: https://github.com/mattpocock/skills/tree/main/skills/engineering/pr (v1.3.1)
---

# Writing a PR body

A PR must be easy for a human to review: concise, with concrete evidence, and an honest statement of how dangerous the merge is. The body starts at the first heading, with no preamble. Keep prose short.

## Project config

Read `.claude/skill-config/pr.md` before anything else. If it is missing, ask the user for these values (offer the defaults), write the file, then continue.

| Key | Meaning | Default |
|---|---|---|
| `one_way_doors` | Numbered list of what is destructive or hard to reverse in this repo, with paths where they exist | none: judge each PR |
| `door_check` | Command that lists changed files touching door paths, and how it signals a hit | none |
| `door_label` | Label for PRs with a one-way door | `one-way-door` |
| `door_merger` | Who merges one-way-door PRs, and under what conditions | the user |
| `auto_merge` | Command for every other PR | `gh pr merge --auto --squash` |
| `extra_steps` | Extra steps for specific paths (e.g. a dry run before infra deploys) | none |

## Template

```
## Summary
<one visual: pseudocode | call tree | file tree | shaped diff | mermaid, next to one or two sentences>

## Evidence
- **Before:** <failing test / output / screenshot or browser-test output>
  **After:** <passing test / output>

## Merge Danger
**Door:** one-way | two-way — <why, one line>
**Blast Radius:** <one word> — <what could break if this is wrong>

Closes #n
```

## Rules

- **Summary**: pick the smallest view that makes the point. Pseudocode for logic, a call tree for control flow, a component tree for UI, a shallow file tree for a broad refactor, a shaped `diff` when the point is what changes (e.g. `+clip restore <id>   # NEW: undo delete, idempotent`), Mermaid for interactions. Usually one visual, rarely more. Understand the why before the how.
- **Evidence**: a before and an after. "Tests are green" alone is a claim, not evidence. Show the exact test that failed and now passes (pseudocode is fine) or the output that changed. For UI, paste the browser-test output or describe what was looked at (`gh` cannot upload images).
- **Merge Danger**: two-way = cheap to revert; one-way = destructive or hard to reverse. Be most suspicious of your own "two-way, small blast radius". Blast radius names what could break: tenants, API consumers, layout, cost per job, published content.
- **Batch PRs**: one Merge Danger line per issue, plus an overall one that takes the worst door.
- If the `review-and-fix` skill ran, include its output under Evidence (what the reviewer fixed, with commit SHA).
- Run `door_check` if set. Items of `one_way_doors` without paths are your judgement.

## Merge rule

If the PR has at least one one-way door (declared in Merge Danger **or** found by `door_check`):

- **No auto-merge.**
- Add `door_label`: `gh pr edit <n> --add-label <door_label>`.
- Comment on the PR and on the issue with the risk summary: "One-way door: <which>, blast radius <what>."
- `door_merger` merges it deliberately, when CI is green. When in doubt, do not merge and ask the user.
- Follow `extra_steps` for the paths they name.

Every other PR goes to `auto_merge`.
