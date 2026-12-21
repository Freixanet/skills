#!/usr/bin/env python3
"""Single source of truth for this catalog: skills/<name>/SKILL.md.

Commands
  new <name>   Scaffold skills/<name>/SKILL.md from the template.
  build        Regenerate the marketplace, the README catalogs and downloads/*.zip.
  check        Validate every skill and fail if generated files are out of date (CI).
  package      Write dist/<name>.zip for each skill (upload format for Claude.ai).

Requires Python 3.9+ and PyYAML.
"""
from __future__ import annotations

import json
import re
import sys
import zipfile
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
TEMPLATE = ROOT / "templates" / "skill" / "SKILL.md.template"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
DIST = ROOT / "dist"
DOWNLOADS = ROOT / "downloads"

REPO = "Freixanet/skills"
MARKETPLACE_NAME = "freixanet-skills"
OWNER = {"name": "Marcos Freixanet"}
LICENSE = "MIT"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
MAX_NAME, MAX_DESCRIPTION, MAX_SUMMARY = 64, 1024, 160
CATEGORIES = {
    "thinking": "pensamiento",
    "writing": "escritura",
    "productivity": "productividad",
    "design": "diseño",
    "development": "desarrollo",
    "business": "negocio",
    "learning": "aprendizaje",
}

READMES = {
    ROOT / "README.md": {
        "empty": "_No skills published yet. The first ones are on their way._",
        "header": "| Skill | What it does | Category | Version | Claude Code | Claude.ai |",
        "download": "Download",
        "summary_key": "summary",
        "categories": {k: k for k in CATEGORIES},
    },
    ROOT / "README.es.md": {
        "empty": "_Todavía no hay skills publicadas. Las primeras están en camino._",
        "header": "| Skill | Qué hace | Categoría | Versión | Claude Code | Claude.ai |",
        "download": "Descargar",
        "summary_key": "summary_es",
        "categories": CATEGORIES,
    },
}
START, END = "<!-- catalog:start -->", "<!-- catalog:end -->"


# --------------------------------------------------------------------------- #
# Loading and validation
# --------------------------------------------------------------------------- #
def read_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise ValueError("missing YAML frontmatter delimited by '---' lines")
    data = yaml.safe_load(match.group(1)) or {}
    if not isinstance(data, dict):
        raise ValueError("frontmatter must be a YAML mapping")
    return data


def load_skills() -> tuple[list[dict], list[str]]:
    skills, errors = [], []
    if not SKILLS_DIR.is_dir():
        return skills, errors
    for folder in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        where = f"skills/{folder.name}"
        skill_md = folder / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{where}: missing SKILL.md")
            continue
        try:
            fm = read_frontmatter(skill_md)
        except (ValueError, yaml.YAMLError) as exc:
            errors.append(f"{where}/SKILL.md: {exc}")
            continue
        errors.extend(f"{where}/SKILL.md: {e}" for e in validate(folder.name, fm))
        skills.append({"dir": folder.name, "fm": fm})
    return skills, errors


def validate(dirname: str, fm: dict) -> list[str]:
    errs = []
    name = fm.get("name")
    desc = fm.get("description")
    meta = fm.get("metadata") or {}

    if not isinstance(name, str) or not name:
        errs.append("'name' is required")
    else:
        if name != dirname:
            errs.append(f"'name' ({name}) must match its folder ({dirname})")
        if len(name) > MAX_NAME or not NAME_RE.match(name):
            errs.append("'name' must be lowercase letters, digits and single hyphens, max 64 chars")
        if "claude" in name or "anthropic" in name:
            errs.append("'name' cannot contain the reserved words 'claude' or 'anthropic'")

    if not isinstance(desc, str) or not desc.strip():
        errs.append("'description' is required")
    else:
        if len(desc) > MAX_DESCRIPTION:
            errs.append(f"'description' is {len(desc)} chars, max {MAX_DESCRIPTION}")
        if re.search(r"<[^>]+>", desc):
            errs.append("'description' cannot contain XML/HTML tags")

    if not isinstance(meta, dict):
        errs.append("'metadata' must be a mapping")
        return errs
    for field, note in (
        ("summary", "one line for the catalog"),
        ("summary_es", "one line in Spanish for README.es.md"),
    ):
        value = meta.get(field)
        if not isinstance(value, str) or not value.strip():
            errs.append(f"'metadata.{field}' is required ({note})")
        elif len(value) > MAX_SUMMARY:
            errs.append(f"'metadata.{field}' is {len(value)} chars, max {MAX_SUMMARY}")
    if not SEMVER_RE.match(str(meta.get("version", ""))):
        errs.append("'metadata.version' must be semver, e.g. \"1.0.0\" (quoted)")
    if meta.get("category") not in CATEGORIES:
        errs.append(f"'metadata.category' must be one of: {', '.join(sorted(CATEGORIES))}")
    if fm.get("license") != LICENSE:
        errs.append(f"'license' must be {LICENSE}")
    return errs


# --------------------------------------------------------------------------- #
# Generated files
# --------------------------------------------------------------------------- #
def marketplace(skills: list[dict]) -> str:
    plugins = []
    for s in skills:
        fm, meta = s["fm"], s["fm"]["metadata"]
        entry = {
            "name": fm["name"],
            "description": meta["summary"],
            "version": str(meta["version"]),
            "author": OWNER,
            "license": LICENSE,
            "category": meta["category"],
            "homepage": f"https://github.com/{REPO}/tree/main/skills/{fm['name']}",
            "source": "./",
            "strict": False,
            "skills": [f"./skills/{fm['name']}"],
        }
        keywords = [k.strip() for k in str(meta.get("keywords", "")).split(",") if k.strip()]
        if keywords:
            entry["keywords"] = keywords
        plugins.append(entry)
    doc = {
        "$schema": "https://anthropic.com/claude-code/marketplace.schema.json",
        "name": MARKETPLACE_NAME,
        "description": "AI agent skills by Marcos Freixanet. Install them one at a time.",
        "owner": OWNER,
        "plugins": plugins,
    }
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def catalog_block(skills: list[dict], cfg: dict) -> str:
    if not skills:
        body = cfg["empty"]
    else:
        rows = [cfg["header"], "| --- | --- | --- | --- | --- | --- |"]
        for s in skills:
            fm, meta = s["fm"], s["fm"]["metadata"]
            n = fm["name"]
            summary = meta[cfg["summary_key"]].replace("|", "\\|")
            category = cfg["categories"][meta["category"]]
            rows.append(
                f"| [`{n}`](skills/{n}) | {summary} | {category} | {meta['version']} "
                f"| `/plugin install {n} --marketplace {REPO}` "
                f"| [{cfg['download']}](https://github.com/{REPO}/raw/main/downloads/{n}.zip) |"
            )
        body = "\n".join(rows)
    return f"{START}\n{body}\n{END}"


def render_readme(path: Path, skills: list[dict]) -> str:
    text = path.read_text(encoding="utf-8")
    cfg = READMES[path]
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        raise SystemExit(f"{path.name}: catalog markers not found")
    block = catalog_block(skills, cfg)
    return pattern.sub(lambda _: block, text)


def expected_outputs(skills: list[dict]) -> dict[Path, str]:
    out = {MARKETPLACE: marketplace(skills)}
    for path in READMES:
        out[path] = render_readme(path, skills)
    return out


def zip_entries(skill_dir: str) -> dict[str, bytes]:
    folder = SKILLS_DIR / skill_dir
    return {
        f.relative_to(SKILLS_DIR).as_posix(): f.read_bytes()
        for f in sorted(folder.rglob("*"))
        if f.is_file() and f.name != ".DS_Store"
    }


def zip_is_current(path: Path, entries: dict[str, bytes]) -> bool:
    """Compare contents, not bytes: compression can differ between machines."""
    try:
        with zipfile.ZipFile(path) as zf:
            return {n: zf.read(n) for n in zf.namelist()} == entries
    except (OSError, zipfile.BadZipFile):
        return False


def write_zip(path: Path, entries: dict[str, bytes]) -> None:
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, data in entries.items():
            zf.writestr(name, data)


def stale_downloads(skills: list[dict]) -> list[Path]:
    """Zips in downloads/ that are missing, outdated or left over from a removed skill."""
    wanted = {DOWNLOADS / f"{s['dir']}.zip": zip_entries(s["dir"]) for s in skills}
    stale = [p for p, entries in wanted.items() if not zip_is_current(p, entries)]
    return stale + [p for p in sorted(DOWNLOADS.glob("*.zip")) if p not in wanted]


# --------------------------------------------------------------------------- #
# Commands
# --------------------------------------------------------------------------- #
def require_valid() -> list[dict]:
    skills, errors = load_skills()
    if errors:
        print("Validation failed:", *[f"  - {e}" for e in errors], sep="\n", file=sys.stderr)
        sys.exit(1)
    return skills


def cmd_build() -> None:
    skills = require_valid()
    for path, content in expected_outputs(skills).items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    DOWNLOADS.mkdir(exist_ok=True)
    names = {s["dir"] for s in skills}
    for path in stale_downloads(skills):
        if path.stem in names:
            write_zip(path, zip_entries(path.stem))
        else:
            path.unlink()
    print(f"Built catalog with {len(skills)} skill(s).")


def cmd_check() -> None:
    skills = require_valid()
    stale = [
        str(p.relative_to(ROOT))
        for p, content in expected_outputs(skills).items()
        if not p.is_file() or p.read_text(encoding="utf-8") != content
    ]
    stale += [str(p.relative_to(ROOT)) for p in stale_downloads(skills)]
    if stale:
        print("Out of date (run: python3 scripts/skills.py build):", *stale, sep="\n  ", file=sys.stderr)
        sys.exit(1)
    print(f"OK: {len(skills)} skill(s) valid, generated files up to date.")


def cmd_package() -> None:
    skills = require_valid()
    DIST.mkdir(exist_ok=True)
    for old in DIST.glob("*.zip"):
        old.unlink()
    for s in skills:
        target = DIST / f"{s['dir']}.zip"
        write_zip(target, zip_entries(s["dir"]))
        print(f"dist/{target.name}")
    print(f"Packaged {len(skills)} skill(s).")


def cmd_new(name: str) -> None:
    if not NAME_RE.match(name) or len(name) > MAX_NAME:
        sys.exit("Name must be lowercase letters, digits and single hyphens, max 64 chars.")
    folder = SKILLS_DIR / name
    if folder.exists():
        sys.exit(f"skills/{name} already exists.")
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text(
        TEMPLATE.read_text(encoding="utf-8").replace("{{name}}", name), encoding="utf-8"
    )
    print(f"Created skills/{name}/SKILL.md. Fill it in, then run: python3 scripts/skills.py build")


def main(argv: list[str]) -> None:
    commands = {"build": cmd_build, "check": cmd_check, "package": cmd_package}
    if len(argv) == 2 and argv[0] == "new":
        cmd_new(argv[1])
    elif len(argv) == 1 and argv[0] in commands:
        commands[argv[0]]()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
