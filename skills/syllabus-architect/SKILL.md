---
name: syllabus-architect
description: Designs the most effective, reliable and useful study syllabus, curriculum or roadmap to master any discipline, technical skill, academic degree or professional project from zero to expert level. Cross-checks the outline against real standards (leading universities, accreditation bodies, official documentation and industry benchmarks), builds a strict dependency graph with no overlaps, selects verified resources, defines actionable exit tests, hours anchored to real workload, explicit exclusions and noise to avoid. Use whenever the user asks for a syllabus, curriculum, course outline, roadmap, study path or learning plan to master a subject, degree, language, trade or professional project.
license: MIT
metadata:
  summary: Designs evidence-based study syllabi and roadmaps from zero to expert, with strict dependency graphs, verified resources and actionable exit tests.
  summary_es: Diseña temarios y hojas de ruta de cero a experto con grafo estricto de dependencias, recursos verificados y pruebas de salida accionables.
  version: "1.1.0"
  category: learning
  keywords: "syllabus, curriculum, roadmap, study plan, learning path, self-study, education"
---

# Syllabus Architect

Designs study plans, syllabi and roadmaps at reference-level quality for any goal, from a programming language or a professional app up to the full equivalent of a university degree. It prioritises reliability checked against real standards, a strict dependency order with no duplication, actionable mastery gates, realistic hours and the removal of noise.

## When to use this skill

  - The user asks for a syllabus, curriculum, course outline, roadmap or study plan to learn or master any subject.
  - The user wants to reach a level equivalent to a university degree, a rigorous certification or an industry professional standard on their own.
  - The user wants a structured plan from scratch to build a product or master a complex discipline without getting lost in scattered tutorials.
  - The user asks to expand a specific phase of a macro map previously generated with this skill.

Do not use it when the user only wants an explanation of one isolated concept, or when they want to start an interactive exercise session without first asking for a syllabus.

## Step 1: Adaptive calibration

Assess whether the user's goal already fixes the destination and the final level.

  - **Clear, bounded goal** (for example, "master electrical engineering at university-graduate level" or "build a professional iOS app from scratch"): do not stop the user with questions. Start directly, assuming a beginner level (unless they state another baseline), and state your 2 or 3 operating assumptions up front so they can adjust them later.
  - **Ambiguous specialisation or ceiling** (for example, "learn Python", where automation, backend, data and systems differ radically, or "learn finance"): ask **at most 3 short questions** (starting level, concrete goal or professional branch, weekly hours available), and include one recommended default option for each so the user can move forward without friction.

## Step 2: Classify the nature and scale

Classify the goal along two axes before researching, because they determine the architecture of the syllabus and the delivery format.

### Axis A: Nature of the goal

  - **Academic or scientific discipline** (electrical engineering, physics, economics, law): requires a formal chain of mathematical and conceptual prerequisites, triangulation against university study plans and canonical textbooks, exam problems, and explicit solutions for the experimental or laboratory part.
  - **Language, tool or technical competence** (Python, SQL, cybersecurity, applied statistics): requires internal mental models of how the system works, idiomatic real-world use, debugging, performance, testing and current production standards.
  - **Product or professional project build** (professional iOS app, complete SaaS, trading engine): requires reverse design from the deployed final product (architecture, persistence, concurrency, interface, testing, deployment and maintenance) so that each theory block serves the build directly.
  - **Trade, language or performance skill** (negotiation, technical writing, German C1, chess): requires deliberate practice, measurable repetition volume, external feedback and simulations under real conditions.

### Axis B: Scale and delivery strategy

  - **Compact or intermediate scale (up to ~400 hours)**: deliver the complete syllabus, broken down module by module, in a single response.
  - **Macro scale (more than ~400 hours, such as a full degree or career path)**: use two-level delivery so depth is not sacrificed to length limits. First deliver the **complete Macro Map** (every phase from start to finish, the dependency graph, total hours and hours per phase, integrating milestones and overall architecture) together with the **full detailed breakdown of Phase 0 and Phase 1**, ready to start today. At the end, state exactly how to request the expansion of Phase 2 and beyond.

## Step 3: Check against real standards (mandatory)

Do not design the outline from memory. Use web search to check the curriculum against real, current references:

1.  **Academic disciplines**: consult study plans from leading universities (for example, MIT OpenCourseWare, Stanford, ETH Zurich or accredited degrees) and the accreditation or curriculum body that governs the field. Use them to identify all compulsory core subjects and their real prerequisites. Verify each body and its current criteria before citing it. Orientative reference table:

    | Field | Accreditation or curriculum reference |
    | --- | --- |
    | Engineering | ABET (USA); EUR-ACE label, awarded through ENAEE (Europe) |
    | Computing | ACM/IEEE-CS curriculum guidelines (recommendations, not accreditation); ABET for computing programmes |
    | Mathematics | MAA CUPM Curriculum Guide |
    | Statistics | ASA GAISE guidelines for undergraduate statistics |
    | Physics | APS guidelines for undergraduate physics programmes |
    | Chemistry | ACS accreditation of undergraduate chemistry programmes |
    | Economics | CORE (Curriculum Open-access Resources in Economics) |
    | Business and management | AACSB; EQUIS |
    | Law | ABA Section of Legal Education (JD programmes, USA) |
    | Medicine | WFME global standards for medical education; LCME (MD programmes, USA) |
    | Nursing | ACEN or CCNE (USA) |
    | Psychology | APA guidelines for the undergraduate psychology major; APA accreditation of doctoral clinical programmes |
    | Architecture | NAAB (USA) |
    | Music | NASM |
    | Teacher education | CAEP (USA) |
    | Veterinary medicine | AVMA Council on Education |
    | Languages | Council of Europe CEFR levels, with official exams (DELE, Goethe, DELF/DALF, TOEFL, IELTS) as exit tests |

    If the field is not listed, use the national university plans and the professional body of that field, and state which ones you used.
2.  **Technical skills and products**: verify current official documentation, current ecosystem versions, recommended frameworks today, and the real requirements of professional or senior-level work, so that outdated material is discarded.
3.  **Triangulation and exclusion audit**: cross at least 2 or 3 reference sources to separate the indisputable core from passing trends or the bias of a single course. Explicitly confirm that you have not omitted any compulsory core block from the standards you cite. If you decide to leave out or move to electives any part of the standard, declare it transparently in the header.
4.  **Resource hygiene and anti-overlap rule**: recommend only books, open courses, official documentation or repositories whose existence, authorship and currency you have verified. Never invent links, editions or chapter numbers you have not confirmed. Limit each block to **1 main primary resource and 1 secondary resource for cross-checking or practice** (avoid long lists that paralyse). Choose the best resources by technical quality, in English or Spanish depending on where the higher standard is, and always state the language. **Anti-overlap rule**: never chain two introductory or equivalent courses from start to finish (for example, two introductory subjects on the same language, back to back). If the second reference resource contributes key blocks after a base is already covered, specify exactly which weeks, topics or opening chapters the student should skip.
5.  **If you cannot verify**: if no web search or source access is available, say so in the header, label every resource and standard as unverified, and do not present the outline as checked against standards.

## Step 4: Reverse design and dependency graph

Before drafting the modules, fix the technical backbone of the roadmap:

1.  **Observable definition of mastery (final goal)**: write 3 to 5 verifiable criteria describing what the person who completes the roadmap must be able to solve, design or build unaided. Vague goals such as "understand the fundamentals well" are not allowed.
2.  **Phase 0 (bridging prerequisites)**: if the goal requires prior foundations (mathematics, terminal use, logic, physics), create an explicit Phase 0 with a quick diagnostic test so that anyone who already has those foundations can skip it without losing time.
3.  **Strict order with no conceptual debt, and balance in parallel**: order phases and modules as a directed dependency graph. No module may depend on a concept that appears later. Assign **one core course per module** in the Macro Map (never bundle two complete university subjects into one module). Where the graph allows blocks to run in parallel, balance theory and practice so there are no consecutive stretches of more than ~200 purely theoretical hours without interleaved building or real code.

## Step 5: Mandatory deliverable structure

Use a clean, scannable format with no motivational filler.

### Roadmap header

  - **Objective and reference standard**: the exact level this syllabus certifies, and the real benchmarks it was checked against.
  - **Exclusions and scope decisions**: a transparent statement of any compulsory block of the cited standard that has been excluded, deferred to specialisation or replaced, with the exact reason, so no false equivalence is promised.
  - **Starting assumptions**: the assumed starting level and the indicative weekly commitment used to calculate timelines.
  - **Final mastery criterion**: a short list of deliverables or integrating exams that prove the goal has been reached.
  - **General map (Markdown table)**: a table with Phase, Key modules, Previous dependency, Estimated hours and Closing milestone. In macro scale, this table covers 100% of the full route with one core course per module, and the sum of hours across the detailed modules must fall within the stated range of each phase.

### Mandatory contract for each detailed module

Every module (in complete roadmaps and in the expanded phases of macro roadmaps) must include these 6 fields:

1.  **Prerequisites and position in the graph**: the exact modules needed before starting, and what it unlocks when completed.
2.  **Irreducible core**: a concrete, specific list of the concepts, laws, techniques or mechanisms that must be mastered (no generic labels such as "advanced topics"). If a key technical term appears for the first time, briefly explain in practical terms what it means.
3.  **Curated resources (maximum 2 to 3)**: a primary resource plus a practice or cross-check resource, stating the language and the exact part to cover (blocks, topics or official sections). If the course overlaps at the start with a previous module, state explicitly from which week or chapter to begin.
4.  **Verifiable exit test (Mastery Gate)**: must be **100% actionable with no hidden friction**. Always point to an existing, accessible artefact (a published official exam with a marking scheme, an official test suite, or a project with specifications and closed objective criteria). Never invent "phantom" exams the student would have to create. If the grading tool requires a technical step that self-learners may not be able to take (for example, running a university autograder locally without student credentials), say so explicitly. In subjects where self-marking tends to mislead (such as mathematical proofs or open-ended architecture), define a strict verification protocol (step-by-step rubric, cross-validation with an external evaluator, or property-based tests).
5.  **What to ignore and typical mistakes**: sector noise, premature or outdated topics that are best skipped for now, and classic failures that slow progress.
6.  **Estimated hours (anchored to real workload)**: a realistic range of active study hours, indicating the approximate split between theory and practice. Anchor the estimate to the verifiable workload of the format. As a reference, ECTS credits measure student workload: 1 ECTS is about 25 to 30 hours, so a 6-ECTS core subject with problem sets and exams is roughly 150 to 180 hours; a bounded guided project block is typically 40 to 70 hours. Check relative consistency between modules so that a dense university course is never allotted less time than a shorter practical module.

### Protocol for expanding phases (macro roadmaps)

When the user asks to expand a later phase (for example, "expand Phase 2"):

  - Keep exactly the same phase and module IDs and the dependency chain of the Macro Map.
  - Run a specific web search to check the best resources and current subtopics for that particular phase, applying the anti-overlap rule and the realistic hour anchoring.
  - Deliver the full 6-field contract for every module in the phase without summarising or omitting subtopics.

## Step 6: Operational reality audit and blind spots

Always close the roadmap with a brief, honest section covering:

  - **Real bottlenecks**: the exact point where most people get stuck or drop out, and how to get past it.
  - **Theory versus real-world gap**: which parts of the goal cannot be learned by reading alone (for example, physical laboratory work, team code review or live feedback), and the most effective practical substitute for a self-learner (simulators, affordable hardware kits, automated tests, reading real source code, or external marking).
  - **Recommended cadence and coherent starting point**: a practical distribution of sessions (theory/practice ratio, pairing theory with building where the graph allows parallel work, and cumulative review). The first recommended step to start today must strictly respect the graph: if a Phase 0 exists, start with its diagnostic test or with M0.1, never sending the student straight to Phase 1 without passing that filter.

## Mistakes to avoid

  - **Padding the outline**: do not add "just in case" modules that do not serve the exit standard. Secondary material goes in a short "optional branches" note or in "what to ignore".
  - **Silently omitting parts of the cited standard**: do not claim equivalence with a real degree or accreditation if core compulsory subjects were left out without being declared under "Exclusions and scope decisions".
  - **Chaining redundant courses or stacking subjects in one module**: do not repeat equivalent introductions without saying which blocks to skip, and do not bundle two complete core courses into one module of the Macro Map.
  - **Compressing an entire degree into a shallow list**: if the goal requires more than 400 hours, trying to detail everything in one message produces generic filler. Always use the complete Macro Map plus phase-by-phase expansion.
  - **Recommending unverified fashionable tutorials**: prefer canonical textbooks, top-tier open university courses and official documentation over ephemeral blogs or low-density commercial courses.
  - **Weak or phantom exit tests**: avoid criteria such as "write a summary" or "make sure you understand X", and exams that have no source. Every gate must be executable today without hidden access barriers.
  - **Unrealistic or miscalibrated time estimates**: do not underestimate complete university courses or invert the relative workload between modules. Check that the hour totals and the numbered format are consistent before delivering.
