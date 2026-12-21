# Approach by goal

Read only the section for the main goal. These are guides: include only the sections that have support and help that reader.

## Adoption (library, CLI, SDK, app)

Follow the "progressive JPEG" idea from Evil Martians (`good-readme`): the whole picture comes first, and the detail follows.

1. What it does and how it helps. Add a difference from other options only if it is proven.
2. A short example with its real output. If you do not know the output, show the usage and ask for the output outside the document.
3. Installation of the published version, and requirements.
4. Configuration, links and licence.

This approach is meant to attract users to open source projects and excludes internal documentation: do not carry it over to the other goals.

## Team onboarding (service, monorepo, team tool)

1. What problem the system solves and what is out of scope.
2. Requirements, necessary variables without secret values, startup and tests, with the directory each command runs from.
3. Who to contact and what to do if it fails.
4. Links to documentation that already exists, ordered by what the reader is after: learning, solving a task, understanding a decision or looking something up (the four needs in Diátaxis; they do not require creating folders).

If the user asks for compliance with `standard-readme`, check its current specification.

## Credibility (portfolio, job, clients)

1. Problem, result and demonstration, if there is one.
2. Technical decisions with their trade-offs. If the reason is unknown, describe the choice without inventing one.
3. What the author did and what the team did.
4. Known limits and how to run it.

Do not mention in the document the interview, application or client it is aimed at.

## Personal introduction (`username/username`)

- GitHub shows on the profile the `README.md` in the **root** of a **public** repository with the same name as the account. If it is private or you do not know, say so; do not change visibility on your own initiative.
- Who they are, what they work on, real projects with one concrete line each, and contact details. Simon Willison's profile is the plain model, with automatically updated news if it adds something.
- In a visual profile, graphics accompany the text and do not replace it: if the external service fails, the profile must still be useful. Check that they are readable in light and dark themes.
- `anuraghazra/github-readme-stats` is no longer maintained and points to `stats-organization/github-stats-extended`. The latest stable version of `lowlighter/metrics` is about three years old. Check that any of them is current before recommending it (reviewed in December 2026).
- If it is automated with GitHub Actions: minimum permissions, pinned versions, no exposed secrets, and changes limited to the area between markers.

## Status notice (archived, retired, unmaintained)

Open with the notice, the confirmed date and reason, and the alternative. Explain what happens to people who already use it. The description comes afterwards and does not invite anyone to install it.

## Reuse (data, templates, lists)

- **Data**: origin, columns, licence, gaps and limits. Include code to read it only if you have seen the file format or been given it.
- **Templates**: what they include, what to customise and how to check that they start.
- **Lists**: inclusion criteria and how to propose entries.

## Definition (*Readme Driven Development*)

State on the first screen that this is a proposal that has not been implemented. Separate the problem, the desired behaviour, the illustrative interface and the observable acceptance criteria. Say outside the document which decisions you proposed. If part of it already exists, distinguish what is available from what is planned.
