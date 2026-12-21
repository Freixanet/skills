# Skills

[English](README.md) · **Español**

Skills para agentes de IA creadas por [Marcos Freixanet](https://github.com/Freixanet). Cada una es un conjunto de instrucciones acotado que enseña a un agente a hacer bien un trabajo concreto.

[![Validate](https://github.com/Freixanet/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/Freixanet/skills/actions/workflows/validate.yml)

Siguen el formato abierto [Agent Skills](https://agentskills.io), así que puedes instalarlas en Claude Code, Claude.ai, Codex, Cursor, Gemini CLI y cualquier agente que lea `SKILL.md`.

## Catálogo

<!-- catalog:start -->
| Skill | Qué hace | Categoría | Versión | Claude Code | Claude.ai |
| --- | --- | --- | --- | --- | --- |
| [`readme-architect`](skills/readme-architect) | Deduce para quién es un README y lo redacta, audita o corrige usando solo datos respaldados por el repositorio. | desarrollo | 1.0.0 | `/plugin install readme-architect --marketplace Freixanet/skills` | [Descargar](https://github.com/Freixanet/skills/raw/main/downloads/readme-architect.zip) |
| [`syllabus-architect`](skills/syllabus-architect) | Diseña temarios y hojas de ruta de cero a experto con grafo estricto de dependencias, recursos verificados y pruebas de salida accionables. | aprendizaje | 1.1.0 | `/plugin install syllabus-architect --marketplace Freixanet/skills` | [Descargar](https://github.com/Freixanet/skills/raw/main/downloads/syllabus-architect.zip) |
| [`youtube-signal-filter`](skills/youtube-signal-filter) | Filtra vídeos y canales de YouTube por credibilidad, rigor y ejecutabilidad; separa señal real de clickbait y humo comercial. | aprendizaje | 1.2.0 | `/plugin install youtube-signal-filter --marketplace Freixanet/skills` | [Descargar](https://github.com/Freixanet/skills/raw/main/downloads/youtube-signal-filter.zip) |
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

Para actualizar una skill instalada a una versión nueva (reinicia después Claude Code para aplicarla):

```text
/plugin marketplace update freixanet-skills
/plugin update <nombre-skill>@freixanet-skills
```

### Codex, Antigravity y otros agentes

Instálalas con la CLI [`skills`](https://github.com/vercel-labs/skills) (Node.js 22.20+), que deja cada skill donde la lee cada agente:

```bash
npx skills add Freixanet/skills --list                                                    # ver todas las skills
npx skills add Freixanet/skills -g --skill '*' -a claude-code -a codex -a antigravity     # todas, en tres harnesses
npx skills add Freixanet/skills -g --skill <nombre> -a codex                              # una skill, en un harness
```

`-g` instala las skills para todos tus proyectos (incluido `~/.gemini/config/skills` en Antigravity); quita `-g` para instalarlas solo en el proyecto actual.

También funciona con cualquier otro agente que soporte la CLI, incluidos Cursor, Gemini CLI y OpenCode: ejecuta `npx skills add Freixanet/skills -g` y elige desde la lista.

### Claude.ai y Claude Desktop

Descarga el zip de la skill desde el [catálogo](#catálogo). En Claude, abre [Plugins](https://claude.ai/plugins), pulsa **Add** → **Upload plugin** y elige el zip. Si tu barra lateral aún muestra **Customize**, ve a **Customize > Skills > + > Create skill > Upload a skill**. La ejecución de código debe estar activada en **Settings > Capabilities**.

### A mano

Copia `skills/<nombre-skill>/` en la carpeta de skills de tu agente, por ejemplo `~/.claude/skills/` en Claude Code.

## Uso

Con la skill instalada, pide lo que necesites con tus palabras:

- «Hazme una hoja de ruta para aprender SQL desde cero.» → `syllabus-architect` devuelve un plan modular ordenado por dependencias y contrastado con planes de referencia, con recursos verificados, horas estimadas y una prueba de salida por módulo.
- «¿Qué vídeos de YouTube sobre negociación merecen la pena?» → `youtube-signal-filter` pregunta tus idiomas preferidos, filtra por credibilidad práctica y sesgo comercial, y entrega de 3 a 5 recursos con sus puntos ciegos más descartes destacados.
- «Contrasta el README de este proyecto con el código y corrige lo que esté mal.» → `readme-architect` deduce para quién es el README, ordena por impacto las afirmaciones sin respaldo o desactualizadas y aplica solo las correcciones que se derivan de ellas.

## Cómo están hechas

- **Un trabajo por skill.** La `description` dice qué hace y con qué frases exactas debe activarse, para que el agente la cargue solo cuando ayuda.
- **Instrucciones cortas, detalle bajo demanda.** `SKILL.md` contiene el método; las referencias largas, plantillas y scripts van al lado y solo se leen cuando hacen falta.
- **Versionadas.** Cada skill lleva su propia versión semántica y los cambios quedan en el [changelog](CHANGELOG.md).
- **Comprobadas en CI.** Cada push valida el frontmatter contra la especificación Agent Skills y verifica que el marketplace, este catálogo y los zips de descarga coinciden con las skills del repositorio. Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para añadir o validar una skill en local.

## Feedback

¿Una skill se activa cuando no debe, o no se activa cuando debería? [Abre un issue](https://github.com/Freixanet/skills/issues/new/choose) con el prompt que usaste y lo que pasó.

## Licencia

[MIT](LICENSE)
