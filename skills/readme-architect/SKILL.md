---
name: readme-architect
description: >-
  Works out what a README is for (winning users, onboarding a team, showing technical
  judgement, introducing a person, announcing a shutdown and so on), then creates, audits,
  edits or rewrites it with the approach that fits, for GitHub repositories and profiles.
  Use whenever the user asks for a README, even if they do not state its goal. Also use it
  to design a project from its README before coding (Readme Driven Development), to decide
  which instructions belong in README.md, CONTRIBUTING.md or AGENTS.md, or to answer
  one-off questions such as which README GitHub shows on the repository or profile page,
  which one to edit, how to link from it, or how to change one that is generated
  automatically. Do not use for general GitHub account settings, legal drafting, or
  auditing the instructions of a skill itself.
license: MIT
metadata:
  summary: Works out who a README is for, then writes, audits or fixes it using only facts it can back up from the repository.
  summary_es: Deduce para quién es un README y lo redacta, audita o corrige usando solo datos respaldados por el repositorio.
  version: "1.0.0"
  category: development
  keywords: "readme, github, documentation, profile readme, open source, agents.md, technical writing"
---

# README Architect

A README works when it helps a specific reader take a specific step. What attracts users to a library gets in the way in an internal service, so decide who it is for first, and never state anything you cannot back up.

## References

- `references/approaches-by-goal.md`: when creating, designing or restructuring a README, and always for a personal profile.
- `references/verification.md`: when there are project files or an existing README to check, audit or rewrite, and for questions about which README GitHub shows.
- `references/agent-instructions.md`: when `AGENTS.md`, `CLAUDE.md` or other instructions for coding agents are involved.

## 1. Decide who it is for

Do this when creating, designing, restructuring or auditing. For a typo, a local change or a one-off question, do not analyse the goal or mention it: it does not change the answer.

- **Choose one main goal** and at most one secondary goal: adoption, team onboarding, author credibility, personal introduction, status notice, reuse of a resource, or definition of something not yet built. The main goal decides the opening, the order and what is left out.
- **Order of signals**: what the user asks for comes first; then the moment or reader they want it for; last, what the repository shows. Stars, badges and the tone of the current README do not count: they show what someone once wanted.
- **What the repository suggests**: retired or deprecated → status notice; same name as the account → personal introduction; published package or installable executable → adoption; private registry or assigned owners → team onboarding; mostly data or a base to clone → reuse; no code → definition. A demo or a running application does not decide on its own: it serves both people who want to use it and people assessing its author.
- **If two goals tie, ask, and do not write yet.** Before choosing, look for the second most likely reader and imagine the first section for each. It is a tie if those sections would differ and neither the request, nor the moment, nor a clear sign in the repository rules one out. Mentioning the alternative after writing does not replace the question: the user would already have a whole README to throw away. Ask a single question that describes the readers in plain language. If you cannot ask, or the user tells you to decide, choose and say what would change with the other goal.
- **If the real state contradicts the request** (attracting users to something retired, unpublished or broken), point out the conflict and ask how to resolve it before writing.
- **State the decision in one line**, outside the document: the goal and the signal that decides it. That way the user corrects one sentence, not a whole README.

## 2. Do only what was asked

- **Audit**: do not modify or rewrite. Order findings by impact, each with location, evidence, consequence and fix. Failing to help the intended reader is a finding; zero findings is a valid result. If you only have a summary, do not vouch for what you have not seen.
- **Local change**: touch only that part.
- **Open-ended improvement**: fix what gets in the way and keep the structure and whatever works. If it needs restructuring, explain why before doing it.
- **Audit and fix**: findings first, then only the fixes that follow from them.
- **Question**: answer it without producing files nobody asked for.

## 3. Do not state what you cannot back up

- Do not invent commands, versions, links, licences, figures, results, capabilities or the author's reasons. Do not guess names or identifiers either: an assumption does not go into the document, even if you flag it outside.
- **Optional fact without support**: leave it out. **Essential fact**: ask for it, or deliver the text labelled as a draft, with what is pending outside the publishable block.
- Leave no placeholders in a final text unless the user asks for a template.
- A fact in the old README may be out of date. Separate what the user says, what you have read, what you have run and what is only a proposal.
- If an example can overwrite files, incur charges or change a service, warn before the command.

## 4. Write

- Open by saying in plain language what it is and what it is for, with no advertising adjectives or decorative badges.
- When creating, use the language the user asks for. When editing, keep the document's language even if the user writes in another; notes go in the user's language.
- Leave out instructions for agents, but keep whatever a person needs to install, start or test the project.

## 5. Before delivering

- Read only the title and the first screen: the intended reader must find what they need there.
- Check that relative paths start from the file's real location and that images have alternative text.
- Deliver a file if you can create one, unless the user asks for copyable text. In a block, use an outer delimiter longer than any run of the same character inside.
- Put outside the document what you could not check and what is missing to complete it.
