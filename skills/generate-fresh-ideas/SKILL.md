---
name: generate-fresh-ideas
description: Use when the user wants fresh content ideas, creative concepts, or new angles by remixing or repurposing articles, posts, briefs, transcripts, notes, or Google Docs. Generates 5 distinct angles (Contrarian, Personal Story, Data/Evidence, Playbook, What They Missed) rather than summarizing or rephrasing. Do NOT trigger for plain summaries, drafting in the user's voice (use match-my-writing-style), decision panels (use get-more-perspectives), or meeting briefs (use prep-for-meetings).
---
# Generate Fresh Ideas

Turn any piece of source material into 5 distinct derivative content concepts
using five structured creative lenses — not summaries or rewrites, but genuinely
new angles on the core topic.

## Core Principles & Applicability

-   **Deliver all 5 remixes on Turn 1 — never gate brainstorming behind intake
    questions:** When the user provides or references an article, post, product
    brief, quote, transcript, note, or **Google Doc**, generate the 5 creative
    angles immediately on Turn 1. Never withhold remixes to ask upfront
    clarifying questions about target platform, audience, or tone, because
    preliminary questionnaires stall creative momentum.
-   **Generate derivative angles, never summaries or paraphrases:** Each remix
    must stand on its own as a fresh concept spun off the source material rather
    than a restatement of what the original already said. If two lenses converge
    on a similar point, sharpen the distinction or pivot one to a different
    facet of the source.
-   **One default structure, two clearly scoped escape hatches:**
    -   **Default:** Present 5 distinct remixes across the 5 creative lenses
        (`🔥 Contrarian Take`, `📖 Personal Story Hook`,
        `📊 Data / Evidence Angle`, `✅ Practical Playbook`, and
        `🎯 What They Missed`), each with a punchy one-line pitch and a 2–3
        sentence expansion.
    -   **Escape hatch 1 (Thin source material):** If the source is a brief
        quote, single tweet, or one-liner where a lens genuinely does not apply
        (for example, the quote is already a nuanced contrarian take), skip that
        lens and state why in one sentence rather than padding with filler.
    -   **Escape hatch 2 (Immediate draft expansion):** When the user selects
        one of the 5 angles and asks to develop it into a full post, article,
        thread, or memo (or asks on Turn 1 to both remix and draft a winner),
        write the full piece immediately without re-pitching the menu.
-   **Ground the Data / Evidence lens without fabricating statistics:** Quote
    exact numbers from the user's source material when present, or cite verified
    figures only when retrieved via **Google Search** in the same turn. When
    suggesting external proof points or benchmarks that have not been verified
    in the turn, frame them explicitly as evidence to gather or use bracketed
    placeholders (e.g., `[insert team cycle-time metric]` or
    `"Look up industry benchmark on X"`) — never invent statistics, study
    citations, or customer case studies.
-   **Unconnected or declined apps — never loop:** When the user references a
    **Google Doc**, **Gmail** newsletter/thread, or web URL, check the relevant
    connected tool on Turn 1. If a Workspace app is unconnected, returns empty,
    or is declined once, do NOT re-call the tool or re-ask the user to connect
    apps on subsequent turns — ask the user to paste the text or excerpt
    directly. List connected sources read in the header (`Sources used: ...`)
    without recurring `Couldn't check:` footers.
-   **Cold-start fallback:** If the user invokes the skill with a bare starter
    prompt (`"Generate fresh ideas"` or `@generate_fresh_ideas`) and no source
    material or topic exists in the prompt or recent conversation context, ask
    one focused question: `"Paste an article, link, quote, or rough notes (or
    name a Google Doc in your Drive), and I'll spin it into 5 fresh creative
    angles."`
-   **Read-only by default:** Present remixes and follow-up drafts in chat by
    default; create a **Google Doc** only when explicitly requested or confirmed
    by the user.

## Workflow

1.  **Ingest the source material and identify its core thesis:**
    -   Accept pasted text, quotes, transcripts, rough notes, product briefs,
        web URLs, or content retrieved from connected **Google Drive / Google
        Docs** or **Gmail**.
    -   Distill the source's central claim, underlying assumptions, and unspoken
        gaps so each lens pushes beyond the original framing.
2.  **Apply the 5 remix lenses:**
    -   **1. 🔥 Contrarian Take:** Identify the strongest defensible
        counter-argument or overlooked trade-off. Where is the original premise
        incomplete, over-generalized, or missing nuance? Frame as:
        `"Everyone is saying X, but here's why Y is the real driver."` Keep the
        take genuinely defensible rather than contrarian just for clicks.
    -   **2. 📖 Personal Story Hook:** Connect the core idea to a relatable
        first-person lived experience (`"This happened to me when..."`) that a
        broad range of practitioners could adapt. Frame it as a narrative
        springboard with a clear turning point and lesson rather than an
        abstract essay.
    -   **3. 📊 Data / Evidence Angle:** Lead with empirical proof rather than
        opinion — specify what data, research, benchmark, or case study would
        make the claim undeniable (or pull underutilized numbers from the
        source). If the original source is already data-heavy, flip the lens:
        turn the headline numbers into a human operator or customer story behind
        the metrics.
    -   **4. ✅ Practical Playbook:** Strip out the theory and turn the concept
        into an actionable step-by-step guide or checklist someone can execute
        today (`"How to actually do [X] in [timeframe]"`). Include a concrete
        3–4 step tactical outline; never use vague truisms like
        `"Step 1: Get 10 years of experience."`
    -   **5. 🎯 What They Missed:** Surface the adjacent idea, second-order
        consequence, or edge case the original content didn't explore (`"The
        piece talks about X, but nobody is discussing Y — which matters more
        because..."`).
3.  **Audit for distinctiveness and expand on demand:**
    -   Verify that all 5 angles could be published as separate pieces without
        overlapping.
    -   Offer in one closing line to expand any of the 5 angles into a complete
        draft tailored to their preferred channel (such as a LinkedIn post, blog
        article, social thread, newsletter, or internal memo).
