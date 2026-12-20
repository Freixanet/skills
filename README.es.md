# Skills

[English](README.md) · **Español**

Skills para agentes de IA creadas por [Marcos Freixanet](https://github.com/Freixanet). Cada una es un conjunto de instrucciones acotado y probado que enseña a un agente a hacer bien un trabajo concreto.

[![Validate](https://github.com/Freixanet/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/Freixanet/skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-8A2BE2.svg)](https://agentskills.io)

Siguen el formato abierto [Agent Skills](https://agentskills.io), así que funcionan en Claude Code, Claude.ai, Codex, Cursor, Gemini CLI y cualquier agente que lea `SKILL.md`.

## Catálogo

<!-- catalog:start -->
| Skill | Qué hace | Categoría | Versión | Claude Code |
| --- | --- | --- | --- | --- |
| [`youtube-signal-filter`](skills/youtube-signal-filter) | Filters YouTube videos and channels by credibility, rigour and actionability; separates real signal from clickbait and sales hype. | learning | 1.0.0 | `/plugin install youtube-signal-filter --marketplace Freixanet/skills` |
<!-- catalog:end -->

## Instalación

### Claude Code

Instala cualquier skill en un solo paso (Claude Code 2.1.275 o posterior):

```text
/plugin install <nombre-skill> --marketplace Freixanet/skills
```

En versiones anteriores, añade antes el marketplace:

```text
/plugin marketplace add Freixanet/skills
/plugin install <nombre-skill>@freixanet-skills
```

Para recibir versiones nuevas: `/plugin marketplace update freixanet-skills`.

### Cualquier agente (Codex, Cursor, Gemini CLI, OpenCode…)

Con la CLI [`skills`](https://github.com/vercel-labs/skills) (Node.js 22.20+):

```bash
npx skills add Freixanet/skills --list              # ver qué hay
npx skills add Freixanet/skills --skill <nombre>    # instalar una
```

Añade `-g` para instalarla en todos tus proyectos y no solo en el actual.

### Claude.ai y Claude Desktop

Descarga `<nombre-skill>.zip` de la [última release](https://github.com/Freixanet/skills/releases/latest) y súbelo en los ajustes de Skills de Claude.

### A mano

Copia `skills/<nombre-skill>/` en la carpeta de skills de tu agente, por ejemplo `~/.claude/skills/` en Claude Code.

## Cómo están hechas

- **Un trabajo por skill.** La `description` dice qué hace y con qué frases exactas debe activarse, para que el agente la cargue solo cuando ayuda.
- **Instrucciones cortas, detalle bajo demanda.** `SKILL.md` contiene el método; las referencias largas, plantillas y scripts van al lado y solo se leen cuando hacen falta.
- **Versionadas.** Cada skill lleva su propia versión semántica y los cambios quedan en el [changelog](CHANGELOG.md).
- **Comprobadas en CI.** Cada push valida el frontmatter contra la especificación Agent Skills y verifica que el marketplace y este catálogo coinciden con las skills del repositorio.

## Estructura

```text
skills/<nombre>/SKILL.md        la skill (más references/, scripts/, assets/ opcionales)
.claude-plugin/marketplace.json marketplace de Claude Code, generado
scripts/skills.py               new · build · check · package
templates/skill/                punto de partida para una skill nueva
```

`skills/<nombre>/SKILL.md` es la única fuente de verdad. El marketplace, el catálogo de arriba y los zips de cada release se generan a partir de ella:

```bash
python3 scripts/skills.py new mi-skill   # crear el esqueleto
python3 scripts/skills.py build          # regenerar marketplace y catálogo
python3 scripts/skills.py check          # lo que ejecuta CI
```

## Feedback

¿Una skill se activa cuando no debe, o no se activa cuando debería? [Abre un issue](https://github.com/Freixanet/skills/issues/new/choose) con el prompt que usaste y lo que pasó.

## Licencia

[MIT](LICENSE)
