---
name: youtube-signal-filter
description: Filters YouTube videos and channels on any topic for credible, reliable and actionable knowledge, separating real signal from clickbait, sales hype and filler. Requires an AI model with live YouTube access (for example Gemini or any model with YouTube tools). Use when the user asks for the best YouTube videos or channels on a topic, wants high-quality learning resources, asks whether one or several YouTube links or channels are worth watching, wants to compare videos before watching, or needs low-quality YouTube content filtered out. Do not use to summarise or extract block by block the full content of a video already chosen.
license: MIT
metadata:
  summary: Filters YouTube videos and channels by credibility, rigour and actionability; separates real signal from clickbait and sales hype.
  summary_es: Filtra vídeos y canales de YouTube por credibilidad, rigor y ejecutabilidad; separa señal real de clickbait y humo comercial.
  version: "1.2.0"
  category: learning
  keywords: "youtube, curation, filtering, learning, quality, research"
---

# YouTube Signal Filter

> **Requires a model with live YouTube access** (for example Gemini, or any assistant with YouTube tools). Without it, the skill can only judge what the user pastes.

Audits and filters YouTube content in the user's preferred languages to separate technical, rigorous and actionable knowledge from algorithmic noise, filler and sales hype. It works both to discover the best resources on any topic and to evaluate specific links or channels before the user invests time in watching them.

## When to use this skill

  - The user asks for the best videos, lectures, talks or channels on YouTube to learn or research a specific topic.
  - The user shares one or more YouTube links, titles or channels and wants to know which are worth watching and which to skip.
  - The user wants to separate rigorous, practical content from clickbait, gurus or surface-level information on YouTube.
  - The user wants to compare several videos on the same subject to decide which to watch first or which minutes are worth their time.

## Filtering criteria (Signal vs. Noise)

Evaluate every video and channel against these six objective filters. Popularity, production quality or subscriber count are never proof of quality.

1.  **Operational credibility (skin in the game):** Prioritise people who build, research, operate or execute, in the real world, what they explain, over creators who only repackage articles, books or other YouTubers' videos.
2.  **Causal mechanism over commonplaces:** Require explanations of the how and the why, backed by concrete evidence (data, real demonstrations, cases with figures, code, step-by-step workflows, stated limits and common mistakes). Discard generic listicles ("7 tricks nobody tells you"), motivational slogans and obvious points.
3.  **Real actionability:** Check whether the content lets the viewer apply a method, replicate a process or make a better decision, without depending on buying a later course.
4.  **Incentive and hype audit:** Look beyond one-off sponsorship mentions to the channel's real business model (funnels to paid courses, mentoring, communities, affiliate links or email capture), manufactured outrage and artificially stretched runtime. Claims about a channel's business model must rest on something verifiable (a sales page, an affiliate link, the channel description, an offer visible in the video). If they do not, present them as suspicion, never as fact.
5.  **Information density:** Penalise rambling talks or long podcasts with little substance per minute, unless they have clear chapters or one exceptionally valuable segment.
6.  **Topic-dependent freshness:** In fast-moving fields (AI, programming, digital tools, tax, regulation, markets), prioritise recent material (last 6 to 18 months) and discard outdated tutorials. For lasting fundamentals (mathematics, physics, systems, negotiation, history, classic design), prioritise the best available reference regardless of its date.

## Editorial selection rules

  - **Zero redundancy:** Do not repeat the same author, commercial ecosystem (for example, a company and a collaborator or adviser tied to it) or core concept within one selection. Each chosen video must contribute a distinct, complementary piece of the puzzle.
  - **Scope statement for broad topics:** When a topic has several schools, branches or levels (for example, manual vs. quantitative approaches, or technical vs. strategic), state explicitly which angles the selection covers and which are left out.
  - **Separate anti-hype "Point 0":** If an outstanding video debunks myths or the industry's economics but does not teach how to execute, place it as **Point 0 (optional prior vaccine)** so it does not take a slot in the practical selection.
  - **Mandatory critique of the winners:** No video passes the filter without flaws. Always name its main technical limit, weak assumption or commercial bias to avoid complacent recommendations.

## Language preferences (ask first)

Before any search, check whether the user has stated which languages they want the resources in.

  - **If they have not**, ask one short question before searching: which languages they prefer (for example English, Spanish, or both). Offer the default as the recommendation: **both, with English first for technical topics**.
  - **If they do not answer, or ask you to decide**, use the default and state it in your first line.
  - **Remember the answer** for the rest of the conversation and do not ask again.
  - **Respect the choice strictly.** Do not include resources in a language the user did not choose. If the best material exists only in an excluded language, mention it in one note at the end and do not put it in the selection.

## Quality standard across languages

  - Search only in the languages the user chose.
  - Within those languages, prioritise the one where the greatest technical rigour and practical evidence exist.
  - Never lower the bar just to include a result in a chosen language when it is clearly inferior to the best references. State the language of each resource.
  - When you explain why a video is valuable and a technical term appears, briefly define it in plain words the first time.

## Workflow

### Step 1: Identify the working mode

  - **Discovery mode:** The user proposes a topic, problem or skill and wants the best videos and channels for it.
  - **Triage mode:** The user provides one or more YouTube links, titles or channels to audit whether they are worth watching.
  - **Mixed mode:** If the user shares links and also asks for better alternatives, run Triage mode first, then add a short selection of superior replacements.

### Step 2: Always verify with live tools

Never recommend videos, channels or links from memory, because they expire or may not exist.

  - Use the available YouTube and web search tools to verify real URLs, publication date, duration, authorship, creator reputation, the channel's business model and the actual content. If no tool can access YouTube, use web search, state which data you could not check (for example, duration or internal content), and do not fill the gaps with assumptions.
  - In **Discovery mode**, run searches in the chosen languages aimed at high-signal sources (full courses, technical talks, step-by-step demonstrations, analyses by practitioners, specialised channels) rather than accepting the first viral results.
  - In **Triage mode**, inspect the video's actual content (structure, main arguments, evidence provided and incentives) before giving a verdict. If a tool cannot access the inside of the video, say so transparently and limit the judgement to what is verifiable, without inventing timestamps or quotes.

### Step 3: Filter and score

  - Apply the six Signal vs. Noise criteria and the editorial rules to every candidate reviewed.

  - In **Discovery mode**, decide whether a **Point 0 (optional prior vaccine)** video applies, keep between 3 and 5 actionable, non-redundant resources (three excellent beat five mediocre), and set aside 2 or 3 real examples of popular videos or noise-driven approaches discarded during the search.

  - In **Triage mode**, assign each video one closed verdict:

      - **WATCH IN FULL:** High density, demonstrated credibility and practical value from start to finish.
      - **WATCH KEY SEGMENTS ONLY:** Provides real value but mixes in filler; name the exact minutes or blocks worth watching (only if verified).
      - **SKIP:** Noise, commercial hype, outdated, superficial or redundant information.

  - **Signal** runs from 1 to 10: 1 is pure noise with no useful data, 5 is correct but generic information, and 10 is a reference the user should save.

### Step 4: Deliver the answer in the format for the mode

#### Format for Discovery mode

1.  **Noise map for this topic (2 to 3 lines):** Summarise what kind of junk, clickbait or hype dominates YouTube on this specific topic, so the user knows what to avoid.

2.  **Scope of the selection (1 to 2 lines, when the topic is broad):** State which branches or schools the selection covers and which are deliberately left out (and flag the language if the best resources are only in English).

3.  **Point 0 - Optional prior vaccine (only if applicable):** An empirical or critical resource that debunks the sector's myths before the user starts executing, without taking a slot in the practical list.

4.  **Filtered selection (3 to 5 actionable resources with no overlap, ordered from foundation to execution):** For each resource include:

      - Title, channel, verifiable YouTube link, language, approximate duration and date.
      - **Why it passes the filter:** Author credibility, evidence or rigour that set it apart from the rest.
      - **What you take away and can execute:** What the viewer will know how to do, decide or apply once they finish.
      - **Limit or blind spot:** The channel's main commercial bias, simplified assumption or technical gap it leaves uncovered.

5.  **Notable discards (2 to 3 examples):** Highly viewed videos or common formats found during the search that were left out, and the specific reason for each discard.

#### Format for Triage mode

1.  **Verdict table:** Columns for Video/Channel, Verdict (`WATCH IN FULL`, `WATCH KEY SEGMENTS ONLY` or `SKIP`), Signal (1 to 10) and main reason in one line.
2.  **Brief audit per video:** What real signal it contains, what noise or red flags it shows (including specific segments only if verified), and its main **limit or blind spot**.
3.  **Practical decision:** If several links are analysed, state the order in which to watch the selected ones and which to drop as redundant.

## Common mistakes to avoid

  - Confusing millions of views, cinematic production or attention-grabbing titles with real rigour.
  - Repeating authors, affiliated companies or core concepts within the same selection.
  - Presenting recommended videos as flawless without warning about their commercial funnel or technical gaps.
  - Omitting the real scope when a topic spans several disciplines or schools.
  - Inventing links, titles, dates or timestamps when they could not be verified live.
  - Attributing to a video concepts, techniques or solutions the author does not explicitly explain in that video, even if they are true in the discipline.
  - Padding the list to five recommendations with mediocre videos just to complete it.
  - Giving lukewarm verdicts ("it's fine but it depends"): take a clear position based on the signal and noise criteria.
  - Replacing the filtering with an exhaustive summary of the full video when the user only asked whether it is worth watching.
  - Stating a creator's commercial strategy as fact without verifiable evidence.
