# Skills

**English** · [Español](README.es.md)

AI agent skills by [Marcos Freixanet](https://github.com/Freixanet). Each one is a focused set of instructions that teaches an agent to do one job well.

[![Validate](https://github.com/Freixanet/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/Freixanet/skills/actions/workflows/validate.yml)

Skills follow the open [Agent Skills](https://agentskills.io) format, so you can install them in Claude Code, Claude.ai, Codex, Cursor, Gemini CLI and any other agent that reads `SKILL.md`.

## Catalog

<!-- catalog:start -->
| Skill | What it does | Category | Version | Claude Code | Claude.ai |
| --- | --- | --- | --- | --- | --- |
| [`readme-architect`](skills/readme-architect) | Works out who a README is for, then writes, audits or fixes it using only facts it can back up from the repository. | development | 1.0.0 | `/plugin install readme-architect --marketplace Freixanet/skills` | [Download](https://github.com/Freixanet/skills/raw/main/downloads/readme-architect.zip) |
| [`syllabus-architect`](skills/syllabus-architect) | Designs evidence-based study syllabi and roadmaps from zero to expert, with strict dependency graphs, verified resources and actionable exit tests. | learning | 1.1.0 | `/plugin install syllabus-architect --marketplace Freixanet/skills` | [Download](https://github.com/Freixanet/skills/raw/main/downloads/syllabus-architect.zip) |
| [`youtube-signal-filter`](skills/youtube-signal-filter) | Filters YouTube videos and channels by credibility, rigour and actionability; separates real signal from clickbait and sales hype. | learning | 1.2.0 | `/plugin install youtube-signal-filter --marketplace Freixanet/skills` | [Download](https://github.com/Freixanet/skills/raw/main/downloads/youtube-signal-filter.zip) |
<!-- catalog:end -->

**Before you choose**

- `youtube-signal-filter` needs a model with live access to YouTube, such as Gemini or an assistant with YouTube tools. Without it, the skill can only judge what you paste.
- `syllabus-architect` checks its plans with web search. Without it, the skill marks every resource as unverified.

## Install

### Claude Code

Install any skill in one step (Claude Code 2.1.275 or later):

```text
/plugin install <skill-name> --marketplace Freixanet/skills
```

On older versions, add the marketplace first:

```text
/plugin marketplace add Freixanet/skills
/plugin install <skill-name>@freixanet-skills
```

To update an installed skill to a new version (restart Claude Code afterwards to apply):

```text
/plugin marketplace update freixanet-skills
/plugin update <skill-name>@freixanet-skills
```

### Codex, Antigravity and other agents

Install with the [`skills`](https://github.com/vercel-labs/skills) CLI (Node.js 22.20+), which places each skill where the agent reads it:

```bash
npx skills add Freixanet/skills --list                                                    # see every skill
npx skills add Freixanet/skills -g --skill '*' -a claude-code -a codex -a antigravity     # everything, three harnesses
npx skills add Freixanet/skills -g --skill <name> -a codex                                # one skill, one harness
```

`-g` installs for every project (including `~/.gemini/config/skills` for Antigravity); omit `-g` to install only in the current project.

It also works with any other agent the CLI supports, including Cursor, Gemini CLI and OpenCode: run `npx skills add Freixanet/skills -g` and pick from the list.

### Claude.ai and Claude Desktop

Download the skill's zip file from the [catalog](#catalog). In Claude, open [Plugins](https://claude.ai/plugins), click **Add** → **Upload plugin** and choose the zip. If your sidebar still shows **Customize**, go to **Customize > Skills > + > Create skill > Upload a skill** instead. Code execution must be enabled in **Settings > Capabilities**.

### Manually

Copy `skills/<skill-name>/` into your agent's skills folder, for example `~/.claude/skills/` for Claude Code.

## Use

Once a skill is installed, ask for what you need in your own words:

- `"Make me a study roadmap to learn SQL from scratch."` → `syllabus-architect` returns a dependency-ordered module plan checked against reference curricula, with verified resources, workload hours and an exit test per module.
- `"Which YouTube videos on negotiation are worth watching?"` → `youtube-signal-filter` asks for your preferred languages, filters candidates for practitioner credibility and sales funnels, and returns 3–5 picks with their blind spots plus notable discards.
- `"Check this project's README against the code and fix what is wrong."` → `readme-architect` identifies who the README is for, orders unbacked or outdated claims by impact, and applies only the fixes that follow.

## How the skills are built

- **One job per skill.** The `description` states what it does and the exact phrases that should trigger it, so the agent loads it only when it helps.
- **Short instructions, details on demand.** `SKILL.md` holds the method; long references, templates and scripts sit beside it and are read only when needed.
- **Versioned.** Every skill carries its own semantic version, and changes are recorded in the [changelog](CHANGELOG.md).
- **Checked in CI.** Every push validates the frontmatter against the Agent Skills spec and verifies that the marketplace, this catalog and the download zips match the skills on disk. See [CONTRIBUTING.md](CONTRIBUTING.md) to add or validate a skill locally.

## Feedback

Found a skill that triggers when it shouldn't, or misses when it should? [Open an issue](https://github.com/Freixanet/skills/issues/new/choose) with the prompt you used and what happened.

## License

[MIT](LICENSE)
