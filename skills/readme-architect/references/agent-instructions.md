# README.md, CONTRIBUTING.md and AGENTS.md

## Where each thing goes

| Content | Place |
| :--- | :--- |
| What the project does and how to use it | `README.md` |
| Installing or starting it | `README.md` and, as a literal command, `AGENTS.md` |
| Tests and rules before a PR | `CONTRIBUTING.md`, linked from `README.md`; the commands, also in `AGENTS.md` |
| Conventions that cannot be deduced from the code | `AGENTS.md` and, if they affect people, `CONTRIBUTING.md` |
| Settings specific to one tool | Its own file (`CLAUDE.md`, `.cursor/rules/`, etc.) |
| Generated folder tree, secrets | Nowhere |

What a person needs must not live only in `AGENTS.md`.

## What each agent loads

- **Claude Code**: by default, if there is a `CLAUDE.md` or `CLAUDE.local.md` in the working directory or above it, it does **not** read `AGENTS.md`, and the shared rules are lost without warning. In that case, add the line `@AGENTS.md` to `CLAUDE.md` and keep what it already contains. If there is no `CLAUDE.md`, do not create one: Claude Code reads `AGENTS.md` directly since version 2.1.277. Checked in December 2026 at `https://code.claude.com/docs/en/memory`.
- **Codex**: combines the `AGENTS.md` files from the project root down to the directory it is launched from; the closest one carries more weight. A rule specific to a module goes in that module's `AGENTS.md`; global ones go in the root. An `AGENTS.override.md` replaces the `AGENTS.md` in the same folder.
- **Others**: check in their documentation which files they read before spreading rules across folders.

## How to write an AGENTS.md

- Include only commands, conventions and limits that are in the repository or that its owner has confirmed. It shapes future code changes, so an invented policy does harm; propose yours outside the file.
- Keep what an agent would not deduce by reading the code. There is no minimum length: eight lines can be enough.
- Leave no pending placeholders or empty sections.
- If only the README was requested, mention `AGENTS.md` in one line at most. For personal profiles or repositories without code, do not suggest it.
