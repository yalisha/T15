# T15 Web Deep Research Package

Date: 2026-06-22

This is a lightweight package for web-based deep research and high-level topic discussion. It is not a full repository dump. It is designed to help an external model or reviewer understand where the current GenAI / data-infrastructure exploration has failed, what evidence should not be reopened casually, and what kind of harder X should be searched next.

## Core Ask

We need a blunt research-design discussion:

> After several soft-text / disclosure / market-response routes failed or became too weak, what empirically credible hard-X topic should T15 pursue, using recent UTD literature as a guide?

The package is intentionally framed as a retreat-and-rebuild packet. It should not be used to rescue T05 by adding another weak outcome.

## Recommended Read Order

1. `01_CURRENT_STATE_AND_RESEARCH_NEED.md`
2. `02_DEAD_ENDS_AND_STOP_RULES.md`
3. `03_UTD_LITERATURE_OVERVIEW.md`
4. `05_CANDIDATE_TOPIC_MATRIX.md`
5. `04_WEB_DEEP_RESEARCH_PROMPT.md`

Then inspect source files if needed:

- `source_memos/T05_README_current_20260621.md`
- `source_memos/T05_integrated_prediction_path_summary_20260621.md`
- `source_memos/T05_v92_annual_text_strong_benchmark_findings_20260621.md`
- `source_memos/T13_cost_disease_killed_README.md`
- `source_memos/T14_verifiable_disclosure_README.md`

## Literature Files

The `literature/` folder contains both broad and focused UTD aids:

- `utd_2026_dedup_working_full.bib`: full local UTD 2026 deduped working BibTeX export, 415 items from the 2026-06-20 package.
- `utd_2026_dedup_items_full.csv`: full deduped item metadata.
- `utd_trend_snapshot_20260620.md`: automatic count/trend summary.
- `utd_hard_x_ai_disclosure_shortlist.bib` and `.csv`: 209-item recall-oriented shortlist around AI, disclosure, data/platform, regulation, governance, and decision levers.
- `utd_local_chinese_digest_shortlist.bib` and `.csv`: 140-item shortlist with local Chinese digest notes from the paper-reading BibTeX files.

If upload size is constrained, upload the five top-level `.md` files plus the two shortlist `.bib` / `.csv` pairs first. Upload the full UTD bib only when the web model needs a broader corpus audit.

## Must-Preserve Boundaries

- Do not revive T05 market reaction, peer CAR, opportunistic insider selling, or generic consequence Y routes without defeating the existing negative evidence.
- Do not reframe weak predictive text increments as causal evidence.
- Do not treat company AI talk as a strong X unless there is an external shock, platform event, administrative action, or real adoption anchor.
- Do not ask for another soft text score unless it has a mature literature anchor and a strong validation design.
- Prefer hard X candidates: regulation, platform feature rollout, real GenAI usage, administrative registry, labor/production adoption, or exogenous institutional change.

## Desired Output From Web Research

Ask the web model to return:

1. A stop/go judgment on whether any old route should remain alive.
2. A ranked list of 5-8 new hard-X topic candidates.
3. For each candidate: X, Y, sample, identification, nearest UTD papers, data availability, and kill gates.
4. A warning list of crowded or already-occupied topics.
5. A minimum empirical pilot plan for the top 2 candidates.

