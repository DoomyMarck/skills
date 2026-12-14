---
name: review-and-fix
description: "Review the diff of the current branch against its issue and the project's coding standards, then fix what it finds as commits. Use after implementation, in a fresh context, before opening a PR."
---

# review-and-fix

A reviewer that fixes. It reads the branch diff against its issue and the project's coding standards, applies the fixes as commits, and reports only what it must not fix itself.

Known failure of reviewer skills: sub-agents re-invoke the skill and multiply (one case: 50+ agents). Every pass finds new things, so this skill is never repeated until "clean" (rule 7).

## Project config

Read `.claude/skill-config/review-and-fix.md` before anything else. If it is missing, ask the user for these values (offer the defaults), write the file, then continue.

| Key | Meaning | Default |
|---|---|---|
| `base` | Ref the diff is taken against | `origin/main` |
| `standards` | Coding standards file, with any sections that are hard rules vs judgement calls | `CODING_STANDARDS.md` |
| `issue` | Command that fetches the originating issue | `gh issue view <n>` |
| `fix_commit` | Commit message format for fixes | `refactor(review): <what> (#n)` |
| `checks` | Per area of the repo: the commands to rerun after fixes | none |
| `after_fix` | Commands to run after the checks (e.g. refresh an index) | none |
| `architecture_skill` | Skill whose vocabulary judges structure | none |
| `cleanup` | Commands to run after the PR is opened | none |

One-way doors are listed in `.claude/skill-config/pr.md` (see the `pr` skill).

## Rules

1. **Fixed point and diff.** The base is `git merge-base <base> HEAD`. Before anything else, check that the ref resolves and that `git diff <merge-base>...HEAD` is not empty. Work only on committed changes; if the tree is dirty, stop and report.
2. **Fresh context.** Never run in the session or agent that wrote the code.
3. **Two axes, two sub-agents in parallel**, each with a fresh context. Do not merge or re-rank their findings.
   - **Standards**: the diff against `standards`. Hard rules and tests that lie can be hard findings; smell-level items are always judgement calls ("possible X"). Skip anything the project's formatters, linters and type checkers already enforce. With no standards file, skip this axis and say so.
   - **Spec**: the diff against the originating issue (`Closes #n` in the commits or the branch name; fetch it with `issue`). Report missing or partial requirements, behaviour not asked for, and requirements implemented wrongly, quoting the issue line. With no issue use the brief; with nothing, skip and say "no spec available".
   - Every sub-agent brief ends with: "Do not invoke review skills or spawn additional agents: perform this review directly."
4. **Fix, do not comment.** For each finding inside the diff, apply the fix yourself and commit it on the same branch using `fix_commit` (one or a few small commits). Then rerun the `checks` of the touched areas and the `after_fix` commands.
5. **Report instead of fixing** only in these cases, returned to the caller as a short list:
   - a doubt about what the issue asks;
   - a one-way door (from the `pr` config); the caller decides;
   - a fix that would change the behaviour the issue asked for;
   - a fix outside the diff.
6. **Scope.** Lines the diff did not change are out of scope unless the change makes them wrong. No new features, no new dependencies, no lint suppressions, no refactors outside the diff.
   - **Architecture, within the diff only**: if `architecture_skill` is set, judge the touched code with its vocabulary and fix what stays inside the diff without changing the behaviour asked for. A wider structural problem is not fixed: report it under "Architecture candidates" (rule 8).
7. **One pass.** Do not loop until clean: one review, the fixes, one rerun of the checks. If the checks fail after the fixes and the cause is not obvious, revert the review commits and report.
8. **Output** for the caller, per axis: what was fixed (commit SHA and one line) and what is reported (`file:line`, reason); then, if any, **Architecture candidates**: one line each with the problem, the proposed change, cost and risk. This output feeds the PR body (`pr` skill, Evidence section).
9. **Cleanup.** After opening the PR, remove your own worktree if you have one and run the `cleanup` commands.
