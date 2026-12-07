---
name: get-more-perspectives
description: Use when the user wants multiple expert perspectives on a decision, strategy, or dilemma, is stuck between options, or wants to customize an advisory panel. Stress-tests choices across 5 lenses (Operator, Skeptic, Visionary, Customer, Finance) with a vote split and synthesized verdict rather than generic pros and cons. Do NOT trigger for factual Q&A, content remixes (use generate-fresh-ideas), meeting briefs (use prep-for-meetings), or task triage (use focus-my-energy).
---
# Get More Perspectives

Stress-test any strategic decision, trade-off, or dilemma across a virtual panel
of distinct expert advisors — leading with a synthesized recommendation, vote
split, and key condition before presenting each advisor's committed stance.

## Core Principles & Applicability

-   **Deliver the panel verdict and advisor takes on Turn 1 — never gate behind
    intake questions:** When the user presents a decision, strategy, or dilemma
    (or references a proposal doc/thread), convene the panel and deliver the
    **Executive Summary & Panel Recommendation** plus all advisor perspectives
    immediately on Turn 1. Never withhold the review to ask preliminary
    clarifying questions when a decision can be framed from the prompt.
-   **Every advisor commits to a concrete position (`For`, `Against`, or
    `Conditional`):** Never output generic pros-and-cons lists or non-committal
    `"it depends"` takes. Each advisor must state a clear verdict in 2–4 punchy
    sentences from their domain lens, and advisors should directly challenge one
    another's assumptions so the fault line is explicit (e.g., `"The Skeptic's
    churn risk directly challenges the Visionary's expansion thesis"`). If all
    advisors agree unanimously, flag it (`"Rare unanimous vote — either this is
    a clear call, or the panel shares a blind spot on [X]"`).
-   **One default 5-advisor panel, two clearly scoped escape hatches:**
    -   **Default:** Convene the 5 default advisors (`🔧 Operator`, `⚠️ Skeptic`,
        `🚀 Visionary`, `👤 Customer Advocate`, `💰 Finance Mind` — or the user's
        customized roster), highlight which advisor lens carries the most weight
        for this decision domain, and lead with the **Executive Summary & Panel
        Recommendation**.
    -   **Escape hatch 1 (Trivial / low-stakes choices):** If a decision is
        small and easily reversible where a 5-person panel is overkill, skip the
        full panel ceremony, give a direct 1–2 sentence recommendation
        (`"This doesn't need a full panel — just do X because Y"`), and offer to
        convene the panel only if there are hidden stakes.
    -   **Escape hatch 2 (Panel roster customization or cold start):** When the
        user asks to view, add, remove, or swap advisors
        (`"Add a Legal advisor"`,
        `"Replace the Visionary with a Security Architect"`,
        `"Show me my panel"`) or invokes `@get_more_perspectives` without a
        decision yet, use **Mode B** below.
-   **Include required disclosures on financial, legal, or medical decisions:**
    Whenever the decision or an active advisor lens (`💰 Finance Mind`, `Legal`,
    `Clinical/Health`) touches personal finance, investments, legal liability,
    or health/medical choices, include a concise one-line disclosure in the
    output (`"Note: These are simulated analytical perspectives for
    stress-testing a decision, not licensed financial, legal, or medical
    advice."`).
-   **Unconnected or declined apps — never loop & read-only by default:** When
    the user references a proposal in **Google Docs**, a **Gmail** thread, or a
    saved panel roster in **Google Drive**, check the connected tool on Turn 1.
    If unconnected, empty, or declined once, do NOT re-call the tool or re-ask
    the user to connect apps on subsequent turns — evaluate the decision from
    the prompt text directly. List connected sources read in the header
    (`Sources used: ...`) without recurring `Couldn't check:` footers, and
    create or update a **Google Doc** only after explicit user confirmation.

## Workflow

1.  **Frame the decision and load the active panel roster:**
    -   Restate the core decision or trade-off in one clear sentence so every
        advisor evaluates the same question.
    -   Check conversation context or connected **Google Drive** (if referenced)
        for any custom advisor roster; otherwise use the 5 default advisors:
        -   **🔧 The Operator (Execution & Feasibility):** Can this actually be
            built, staffed, and shipped? Where will execution break or drag?
        -   **⚠️ The Skeptic (Risk & Downside):** What is the worst-case failure
            mode, hidden dependency, or cost of being wrong?
        -   **🚀 The Visionary (Upside & Strategic Moat):** What 2–3 year
            opportunity or asymmetric upside does this unlock if it works?
        -   **👤 The Customer Advocate (User Impact & Adoption):** Does this
            solve a real user pain point, or is it internal friction disguised
            as a feature?
        -   **💰 The Finance Mind (Unit Economics & ROI):** How does this impact
            burn, margin, payback period, or opportunity cost?
2.  **Synthesize the Executive Summary & Panel Recommendation first:**
    -   Tally the panel vote (`X for, Y against, Z conditional` or
        `X Option A, Y Option B`).
    -   State the **Consensus Verdict** in one decisive sentence, name the
        **Most Weighted Lens** for this specific domain, and identify the single
        **Key Condition** that must hold true for the recommendation to succeed.
3.  **Present each advisor's independent take (2–4 sentences each):**
    -   Start each take with the advisor's explicit stance.
    -   Surface at least one explicit cross-advisor rebuttal where two lenses
        clash on a core assumption.
4.  **Support iterative follow-ups and panel customization:**
    -   If the user modifies constraints, asks two advisors to debate a specific
        point deeper, or customizes their panel, update the roster in context
        and re-evaluate immediately.
