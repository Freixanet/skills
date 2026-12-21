# Skills

[English](README.md) · **Español**

Skills para agentes de IA creadas por [Marcos Freixanet](https://github.com/Freixanet). Cada una es un conjunto de instrucciones acotado que enseña a un agente a hacer bien un trabajo concreto.

[![Validate](https://github.com/Freixanet/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/Freixanet/skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-8A2BE2.svg)](https://agentskills.io)

Siguen el formato abierto [Agent Skills](https://agentskills.io), así que puedes instalarlas en Claude Code, Claude.ai, Codex, Cursor, Gemini CLI y cualquier agente que lea `SKILL.md`.

## Catálogo

<!-- catalog:start -->
| Skill | Qué hace | Categoría | Versión | Claude Code | Claude.ai |
| --- | --- | --- | --- | --- | --- |
| [`readme-architect`](skills/readme-architect) | Works out who a README is for, then writes, audits or fixes it using only facts it can back up from the repository. | development | 1.0.0 | `/plugin install readme-architect --marketplace Freixanet/skills` | [Descargar](https://github.com/Freixanet/skills/raw/main/downloads/readme-architect.zip) |
| [`syllabus-architect`](skills/syllabus-architect) | Designs evidence-based study syllabi and roadmaps from zero to expert, with strict dependency graphs, verified resources and actionable exit tests. | learning | 1.1.0 | `/plugin install syllabus-architect --marketplace Freixanet/skills` | [Descargar](https://github.com/Freixanet/skills/raw/main/downloads/syllabus-architect.zip) |
| [`youtube-signal-filter`](skills/youtube-signal-filter) | Filters YouTube videos and channels by credibility, rigour and actionability; separates real signal from clickbait and sales hype. | learning | 1.2.0 | `/plugin install youtube-signal-filter --marketplace Freixanet/skills` | [Descargar](https://github.com/Freixanet/skills/raw/main/downloads/youtube-signal-filter.zip) |
<!-- catalog:end -->

**Antes de elegir**

- `youtube-signal-filter` necesita un modelo con acceso en vivo a YouTube, como Gemini o un asistente con herramientas de YouTube. Sin él, solo puede valorar lo que pegues.
- `syllabus-architect` contrasta sus planes con búsqueda web. Sin ella, marca todos los recursos como no verificados.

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

### Codex, Antigravity y otros agentes

Todo el pack se instala con la CLI [`skills`](https://github.com/vercel-labs/skills) (Node.js 22.20+), que deja cada skill donde la lee cada agente:

```bash
npx skills add Freixanet/skills --list                                              # ver todas las skills
npx skills add Freixanet/skills --skill '*' -a claude-code -a codex -a antigravity  # todas, en tres harnesses
npx skills add Freixanet/skills --skill <nombre> -a codex                           # una skill, en un harness
```

Añade `-g` para instalarlas en todos tus proyectos y no solo en el actual. Las instalaciones globales de Antigravity van a `~/.gemini/config/skills`, y la CLI lo gestiona por ti.

También funciona con cualquier otro agente que soporte la CLI, incluidos Cursor, Gemini CLI y OpenCode: ejecuta `npx skills add Freixanet/skills` y elige desde la lista.

### Claude.ai y Claude Desktop

Descarga el zip de la skill desde el [catálogo](#catálogo). En Claude, abre [Plugins](https://claude.ai/plugins), pulsa **Add** → **Upload plugin** y elige el zip. Si tu barra lateral aún muestra **Customize**, ve a **Customize > Skills > + > Create skill > Upload a skill**. La ejecución de código debe estar activada en **Settings > Capabilities**.

### A mano

Copia `skills/<nombre-skill>/` en la carpeta de skills de tu agente, por ejemplo `~/.claude/skills/` en Claude Code.

## Uso

Con la skill instalada, pide lo que necesites con tus palabras. Por ejemplo:

- «Hazme una hoja de ruta para aprender SQL desde cero.» → `syllabus-architect`
- «¿Qué vídeos de YouTube sobre negociación merecen la pena?» → `youtube-signal-filter`
- «Contrasta el README de este proyecto con el código y corrige lo que esté mal.» → `readme-architect`

## Cómo están hechas

- **Un trabajo por skill.** La `description` dice qué hace y con qué frases exactas debe activarse, para que el agente la cargue solo cuando ayuda.
- **Instrucciones cortas, detalle bajo demanda.** `SKILL.md` contiene el método; las referencias largas, plantillas y scripts van al lado y solo se leen cuando hacen falta.
- **Versionadas.** Cada skill lleva su propia versión semántica y los cambios quedan en el [changelog](CHANGELOG.md).
- **Comprobadas en CI.** Cada push valida el frontmatter contra la especificación Agent Skills y verifica que el marketplace y este catálogo coinciden con las skills del repositorio.

## Estructura

```text
skills/<nombre>/SKILL.md        la skill (más references/, scripts/, assets/ opcionales)
.claude-plugin/marketplace.json marketplace de Claude Code, generado
downloads/<nombre>.zip          formato de subida para Claude.ai, generado
scripts/skills.py               new · build · check · package
templates/skill/                punto de partida para una skill nueva
```

`skills/<nombre>/SKILL.md` es la única fuente de verdad. El marketplace, el catálogo de arriba y los zips se generan a partir de ella. El script necesita Python 3.9 o posterior y PyYAML (`python3 -m pip install pyyaml`):

```bash
python3 scripts/skills.py new mi-skill   # crear el esqueleto
python3 scripts/skills.py build          # regenerar marketplace, catálogo y zips
python3 scripts/skills.py check          # lo que ejecuta CI
```

## Feedback

¿Una skill se activa cuando no debe, o no se activa cuando debería? [Abre un issue](https://github.com/Freixanet/skills/issues/new/choose) con el prompt que usaste y lo que pasó.

## Licencia

[MIT](LICENSE)
