# Verification and preservation

## Which file GitHub shows

- **Repository page**: `.github/README.md`, then `README.md` in the root, and finally `docs/README.md`. If the first one exists, editing the one in the root does not change the page.
- **Profile page** (`username/username`): always the `README.md` in the root, even if `.github/README.md` exists.
- Relative links start from the folder of the edited file: from `.github/`, go up one level with `../`.
- **Generated file**: if it comes from a template or a script, the lasting change goes in the source. Regenerate it and check that the change and the protected areas are kept. If the user asks to edit only the output, warn that it will be overwritten.

## What each source proves

| You want to state | Proven by | Not proven by |
| :--- | :--- | :--- |
| How to install it | The published package and version | The local manifest or the main branch |
| How to start it locally | The scripts of the specific package and their directory | A CI command, which may depend on other steps |
| What an option does | The code and tests of the documented version | The development branch |
| Minimum version | The declared requirement | Having tested a single version |
| That something works | An observed run, with its environment | A configured CI workflow, which may be disabled |
| Why something was decided | The author or a decision document | The code |

- Check the literal command the reader will see: passing tests only support what they cover.
- If two sources clash, first check whether they describe different versions or uses. Someone installing needs the published version; someone contributing needs the one in the code. If the clash remains, explain it and do not present the fact as confirmed.
- Run only what is safe and authorised, and say what you ran and what you only read.

## What to keep when editing or rewriting

Take an inventory before and compare it afterwards. Unless told otherwise, keep:

- Status, migration and security notices.
- Licences, copyright and attributions.
- HTML comments that delimit automated areas, with their content.
- Headings that other documents link to, internal links and translations.
- Known limits and requirements.
