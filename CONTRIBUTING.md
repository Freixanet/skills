# Contributing

`skills/<name>/SKILL.md` (plus optional `references/`, `scripts/` and `assets/` folders beside it) is the single source of truth. `.claude-plugin/marketplace.json`, the catalog tables in `README.md` and `README.es.md`, and `downloads/<name>.zip` are generated from it — do not edit those generated outputs by hand.

## Requirements

- Python 3.9+
- PyYAML (`python3 -m pip install pyyaml`)

## Workflow

Run all commands from the repository root:

```bash
python3 scripts/skills.py new my-skill   # scaffold skills/my-skill/SKILL.md from templates/skill/SKILL.md.template
python3 scripts/skills.py build          # regenerate marketplace, README catalogs and downloads/*.zip
python3 scripts/skills.py check          # validate frontmatter and verify generated files are up to date (CI)
python3 scripts/skills.py package        # write dist/*.zip for tagged GitHub releases
```

## Frontmatter rules

`python3 scripts/skills.py check` enforces:

- `name`: lowercase letters, digits and single hyphens (max 64 characters), matching the folder name under `skills/`, without the reserved words `claude` or `anthropic`.
- `description`: third-person summary of what the skill does and when to trigger it (max 1024 characters, no XML/HTML tags).
- `license`: `MIT`.
- `metadata.summary` (English) and `metadata.summary_es` (Spanish): one line each for `README.md` and `README.es.md` (max 160 characters).
- `metadata.version`: quoted semantic version (for example `"1.0.0"`). Bump it when changing an existing skill and record the change in [CHANGELOG.md](CHANGELOG.md).
- `metadata.category`: one of `business`, `design`, `development`, `learning`, `productivity`, `thinking` or `writing`.
