# skills

Personal agent skills, grouped by kind and improved over time with
[SkillOpt](https://github.com/microsoft/skillopt). Today they ship as a
Claude Code plugin marketplace; each `SKILL.md` follows the open Agent Skills
format so other agents can be added later without copies.

## Plugins

| Plugin | What it holds |
|---|---|
| `programming` | Code review, pull requests and retrospectives |
| `architecture` | Planning, requirements and design interviews |
| `learning` | Tutoring and structured study |
| `media` | Working with video, audio and images |

## Use it in a project

Add to the project's `.claude/settings.json` and enable only the plugins it needs:

```json
{
  "extraKnownMarketplaces": {
    "doomymarck": { "source": { "source": "github", "repo": "DoomyMarck/skills" } }
  },
  "enabledPlugins": {
    "programming@doomymarck": true
  }
}
```

Skills are then called as `<plugin>:<skill>`, e.g. `/programming:pr`.

### Project config

Skills that need project-specific values (test command, main branch, docs folder…)
list them in a **Project config** section of their `SKILL.md`. The values live in
the project at `.claude/skill-config/<skill>.md`; the skill reads that file when it
runs, and on first use asks for the missing values and creates it.

## Conventions

- One `SKILL.md` per skill, at `plugins/<plugin>/skills/<skill>/SKILL.md`, written in English.
- Skills based on someone else's work carry `origin: <url>@<commit>` in their
  frontmatter. If they still contain text from the original, the original
  `LICENSE` sits next to the `SKILL.md`.
- Every change to a plugin bumps its `version` in `.claude-plugin/plugin.json`
  (semver); CI enforces it. Projects follow `main`.

## Recommended third-party skills

Used as-is, installed from their own source rather than copied here:

| Skills | Source |
|---|---|
| Engineering workflow (grilling, PRD, TDD…) | `mattpocock/skills` |
| SEO suite | `AgriciDaniel/claude-seo` (plugin marketplace) |
| Azure | `npx skills add microsoft/azure-skills` |
| Frontend taste | `npx skills add Leonxlnx/taste-skill` |

## License

MIT, see [LICENSE](LICENSE). Skills with their own `LICENSE` file keep it.
