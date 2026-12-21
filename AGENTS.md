# AGENTS.md

- `skills/<name>/SKILL.md` is the single source of truth. Never hand-edit `.claude-plugin/marketplace.json`, `downloads/*.zip`, or the `<!-- catalog:start -->` … `<!-- catalog:end -->` blocks in `README.md` and `README.es.md`.
- After adding or editing any skill, regenerate and verify from the repository root (requires Python 3.9+ and `pyyaml`):
  ```bash
  python3 scripts/skills.py build
  python3 scripts/skills.py check
  ```
- Every `SKILL.md` frontmatter requires `name` (matching folder, no `claude` or `anthropic`), `description` (<= 1024 chars, no XML/HTML tags), `license: MIT`, and `metadata` with `summary` (English, <= 160 chars), `summary_es` (Spanish, <= 160 chars), quoted semver `version`, and `category` (`business`, `design`, `development`, `learning`, `productivity`, `thinking`, `writing`).
- Keep `README.md` and `README.es.md` aligned whenever user-facing documentation changes, and record skill additions or version bumps in `CHANGELOG.md`.
