# Dead Ends and Stop Rules

This file summarizes what should not be reopened casually.

## T05: GenAI Disclosure and Market Recognition

### Market reaction / investor recognition

Status: closed.

Evidence:

- v83 focal market-recognition gate: `NO_PASS`.
- v84 null diagnostics: `CHANNEL_MUTED`.
- GenAI investor-platform Q&A is not a clean event for pricing.

Stop rule:

```text
Do not run more CAR, peer CAR, long-run reversal, or "smart market recognizes credible disclosure" variants unless a new treatment/event definition fundamentally changes the design.
```

### Peer CAR / spillover / downstream stock response

Status: archived.

Reason:

- Results were fragile.
- Industry/theme comovement confounds the interpretation.
- This route became more about rescuing a signal than answering a clean research question.

Stop rule:

```text
Do not use peer stock prices as Y for the next topic unless the X is externally timed and peer exposure is sharply defined before outcomes.
```

### Formal GenAI announcement no-walk x insider selling

Status: closed for now.

Evidence:

- v87 main cell is `RED_LOW_POWER_MAIN_CELL`.
- Announcement no-walk post-12m TMT selling events: 12.
- No-walk TMT selling rate: 11.88%.
- Walk TMT selling rate: 11.76%.
- Fisher p-value: 1.000.

Stop rule:

```text
Do not build an opportunistic insider-selling or pledge/governance heterogeneity battery from this line.
```

### Company-side prediction / measurement validity

Status: bounded, not a mainline hard topic.

Evidence:

- v88 hard-clean CAC merge passes as a data asset.
- Type-proxy direction survives.
- OOF incremental prediction is mixed/weak.
- v92 strong benchmark leaves only tiny annual-text increments after prior channels.

Stop rule:

```text
Keep only as measurement validity / descriptive evidence unless manual D* PPV is strong and OOS gains become clearly positive against strong baselines.
```

## T13: Data Infrastructure and Cost Disease

Status: killed.

Reasons:

- Literature occupancy is high: digital infrastructure / cost disease and computing infrastructure / TFP angles are already crowded.
- Micro pilot fails or reverses, partly contaminated by the 2022-2024 GenAI labor wave.
- Macro broadband is null or has bad pretrends.
- Big-data pilot points in the opposite direction.
- IDC / computing-infrastructure mechanism does not support the intended "service-sector cost-disease relief" story.

Stop rule:

```text
Do not rescue the cost-disease route by swapping X or tuning specifications. Only reopen if the research question changes materially.
```

## T14: Data Exchanges and Verifiable Disclosure

Status: not dead, but lower ceiling and not a generic AI escape route.

What survives:

- A disclosure-behavior paper: data exchanges induce more institution-function-linked, verifiable data-economy disclosure among firms with prior data-washing exposure.
- Walk-the-talk / recognition evidence is construct validity, not a strong downstream causal consequence.

Dead or weak arms:

- Market reaction: null.
- Analyst information environment: null or wrong-sign.
- Debt contracting: failed.
- Bond spread: power gate red.
- Deed/listing/registration evidence: not main-ready.

Stop rule:

```text
Do not use T14 as evidence that every disclosure-behavior project needs another market or financing Y. If a new T15 candidate needs a consequence Y, it must be theoretically closer and data-supported from the start.
```

## General Stop Rules For T15

1. If X is a self-created text score with no external event, require a mature UTD-nearest Y and a serious validation design before running regressions.
2. If the first pilot needs more than two layers of reinterpretation to sound publishable, stop.
3. If sample support is sparse in the main cell, stop before building heterogeneity.
4. If evidence only works in one industry, one city, one year, or one outcome definition, treat it as a diagnostic clue, not a paper.
5. If the proposed Y is "可核验性 / 真实性 / 具体性 / 非模板化" and is self-constructed, label it as mechanism or measurement validation unless a mature literature directly uses that Y as a main outcome.

