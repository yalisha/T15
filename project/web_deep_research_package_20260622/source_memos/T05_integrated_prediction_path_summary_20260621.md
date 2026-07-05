# T05 integrated summary: prediction route is the only live path

> 2026-06-21. This file integrates the current T05 evidence after v85, v86/v86b, the v87 insider-selling pilot, and v88 CAC hard-clean recompute. It is a decision memo, not a new empirical run.

## 0. One-line decision

Yes: the most defensible remaining T05 direction is **prediction / measurement validity**, not market reaction, not opportunism consequences, and not a causal disclosure paper.

The honest current research question is:

```text
Do concrete GenAI answers on the investor-interaction platform predict a firm's subsequent observable AI-action anchors?
```

The stricter version, if D* construct validity passes, is:

```text
Among firms with limited prior public GenAI footprint, do concrete GenAI Q&A disclosures add out-of-sample discovery power for later hard-clean CAC / strict GenAI hiring anchors?
```

This must be written as predictive / descriptive. It cannot be written as investor recognition, causal impact, or AI washing.

## 1. Route map

| route | latest status | keep? | reason |
|---|---:|---:|---|
| Market reaction / investor recognition | `NO_PASS` / `CHANNEL_MUTED` | No | v83/v84 closed it. The pipeline can detect other announcement reactions, but GenAI Q&A is weakly priced. |
| Peer CAR / spillover / downstream CAR | archived | No | Results are fragile and confounded by industry/theme comovement. |
| Formal announcement no-walk × insider selling | `RED_LOW_POWER_MAIN_CELL` | No | v87 no-walk post-12m TMT sell events = 12, below the handoff red threshold; no-walk and walk sell rates are essentially identical. |
| Company-side reduced-form prediction | `AMBER_DESCRIPTIVE` | Yes, bounded | v88 hard-clean CAC keeps positive type-proxy direction, but OOF incremental gain is mixed/weak. |
| OOS text prediction | `PROMISING_MIXED_PENDING` | Maybe | v86b gives positive blind-public sorting signals, but robustness and time split are weak/mixed. |
| CAC hard-clean + D* construct validity | hard-clean done; D* pending | Required | v88 resolves the CAC alias issue; without manual D*, the Y is still not defensible enough. |

## 2. What is actually alive

The live claim is not "the market understands credible GenAI disclosure." It is also not "no-walk firms are opportunistically cashing out."

The live claim is narrower:

```text
Concrete GenAI Q&A responses may contain incremental information about later observable AI actions.
```

The useful conceptual pivot is from **capital-market consequence** to **measurement / prediction validity**:

- The Q&A answer is a forced, firm-authored disclosure micro-signal.
- `commit_ord` / `T3` is a disclosure-specificity measure.
- CAC filings and strict GenAI hiring are observable action anchors.
- The paper's value, if it survives, is that text specificity helps discover future action beyond prior AI footprint and public announcement channels.

## 3. Evidence for the prediction path

### 3.1 Reduced-form signal survives in v85

v85 is not a pass, but it is the strongest current positive evidence.

Key v85 readout:

| sample / outcome | signal |
|---|---:|
| main CAC alias | `commit_ord` about +1.38pp, p≈0.035 |
| zero-core CAC alias | `commit_ord` about +1.93pp, p≈0.025 |
| main minimal verified | `commit_ord` about +4.72pp, p<0.001 |
| zero-core minimal verified | `commit_ord` about +6.98pp, p<0.001 |
| firm-fold OOF main | max ΔAUC about +0.0069 |
| firm-fold OOF zero-core | max ΔAUC about +0.0328 |

Interpretation:

- The direction is consistent.
- The effect is not pure tautology because prior footprint controls and zero-core samples still show signal.
- But the OOF gain is small and partly zero-core driven.
- This was a provisional result because the CAC label was still a v11 alias. v88 has now replaced it with a hard-clean refresh merge.

### 3.2 v86 failed because the blind spot was misdefined

v86's original `0/0` blind spot used an over-broad prior-footprint axis. The result was structurally underpowered:

```text
primary 0/0: N=28, CAC events=0
```

This is not a substantive negative result against prediction. It says the original blind-spot definition was unusable.

### 3.3 v86b made the prediction path plausible, but not safe

v86b repaired the blind spot by using no prior public GenAI footprint + no prior CAC.

Positive evidence:

| check | result |
|---|---:|
| blind-public firms | 917 |
| CAC firm-events | 50 |
| strict hiring firm-events | 204 |
| strict hiring C2 ΔPR-AUC | +0.1265 |
| strict hiring C2 ΔTP@5% | +6 |
| CAC C4 ΔPR-AUC | +0.0414 |
| CAC C4 ΔTP@5% | +7 |

Reasons it is not yet a GO:

- hard-broad robustness is weak/mixed;
- near-template fixed-capacity gains are weak;
- time split weakens sharply;
- CAC was provisional alias at v86b time; v88 has now resolved this, but the hard-clean OOF increment is still mixed/weak;
- the strongest power anchor is hiring, not hard-clean CAC.

So v86b says "there is something worth checking," not "we have a model."

### 3.4 v88 hard-clean CAC keeps direction, but not enough for green

v88 replaced the v11 CAC alias with reviewed hard-clean CAC from the 2026-06-17 refresh.

Key v88 readout:

| check | result |
|---|---:|
| main old alias CAC / hard-clean CAC | `579 / 574` |
| zero-core old alias CAC / hard-clean CAC | `86 / 85` |
| hard-clean CAC `commit_ord`, main | `0.0110`, p≈0.084 |
| hard-clean CAC `commit_ord`, never-announced | `0.0108`, p≈0.082 |
| hard-clean CAC `commit_ord`, zero-core | `0.0176`, p≈0.038 |
| firm5fold ΔPR-AUC old/new, never-announced | `0.0111 / 0.0083` |
| firm5fold ΔPR-AUC old/new, zero-core | `0.0025 / 0.0012` |

Interpretation:

- The hard-clean merge is not the problem; the old alias and new Y are close.
- The reduced-form type-proxy direction survives.
- The deployable OOF increment is weaker than the old alias and too small for a green forecasting claim.
- Therefore v88 is `AMBER_DESCRIPTIVE`, not `GREEN_GO_GATE2`.

## 4. Evidence against continuing consequence routes

### 4.1 Market line is closed

v83/v84 jointly imply:

- The market-reaction story is not robust.
- GenAI Q&A is not a clean event for pricing.
- More CAR / peer CAR / long-run reversal work is likely sunk-cost behavior.

### 4.2 Insider-selling opportunism line is also closed for now

v87 tested the announcement-level no-walk vs walk insider-selling idea.

Core cells:

| cell | events | post-12m TMT secondary-market selling |
|---|---:|---:|
| A_all credible complete12 | 118 | 14 |
| talk_no_walk_ann | 101 | 12 |
| talk_walk_ann | 17 | 2 |
| no-walk broad TMT-or-first-holder | 101 | 16 |

Main contrast:

```text
no-walk TMT selling rate = 11.88%
walk TMT selling rate    = 11.76%
Fisher p = 1.000
```

Even the broader TMT-or-first-holder scope points the wrong way:

```text
no-walk broad rate = 15.84%
walk broad rate    = 29.41%
```

Conclusion: do not build §5 pledge / governance heterogeneity or an insider-selling battery.

## 5. What "prediction" should mean here

The prediction route should not be sold as a general-purpose ML model.

Better framing:

```text
Predictive validity of a GenAI disclosure-specificity measure.
```

This is a measurement/prediction paper, where the contribution is:

1. A firm-authored, mandatory Q&A disclosure setting.
2. A human/LLM-coded specificity measure (`commit_ord` / `T3`).
3. A rare administrative truth anchor: CAC filings across genai service, deep synthesis, and algorithm registrations.
4. A practical question: whether concrete statements help discover later AI actions beyond prior public footprints.

This can support an AJG2 / B-level positioning if the gates pass. It should not be pushed as AJG3 unless incremental OOS prediction against strong baselines becomes clearly positive after hard-clean CAC.

## 6. Remaining gates

### Gate 1: v88 hard-clean CAC merge + OOF recompute

Completed in:

`codex_handoff/qa_text_prediction/07_v88_findings_20260621.md`

Original handoff:

`codex_handoff/qa_text_prediction/06_handoff_v88_cac_hardclean_merge_and_oof_recompute_20260621.md`

Purpose:

```text
Replace v11 CAC alias with reviewed hard-clean CAC Y,
then rerun v85 type-proxy and OOF on the true Y.
```

Result:

| v88 result | interpretation |
|---|---|
| hard-clean merge | PASS |
| type-proxy direction | PASS_DIRECTION |
| OOF incremental prediction | MIXED_WEAK |
| overall | `AMBER_DESCRIPTIVE` |

Do not run v88b/v88c to tune around the answer.

### Gate 2: manual D* construct validity

Use:

`results/v85_company_truth_minimal_gate_20260618/qa_v85_construct_validity_workbench_20260618.csv`

Goal:

```text
60-100 manual D* labels -> PPV for CAC hard / hiring / two-anchor proxies.
```

This answers the core construct question:

```text
Are the observable anchors actually measuring real AI action?
```

If D* PPV is weak, the prediction route becomes only a data asset / descriptive appendix.

## 7. Recommended integrated storyline if gates pass

Working title:

```text
Talk That Walks? Predictive Validity of GenAI Disclosure Specificity in Chinese Investor Q&A
```

Core narrative:

```text
Firms are increasingly asked to explain GenAI plans in public investor-interaction platforms.
Some answers are generic, while others make concrete, verifiable implementation claims.
We test whether this specificity predicts later observable AI actions, using CAC administrative records
and strict GenAI hiring as action anchors.
```

Main tables would be:

1. Measure validity: coding consistency / T3 face validity / examples.
2. Reduced-form prediction: `commit_ord/T3 -> hard-clean CAC/hiring/two-anchor`.
3. Incremental OOS prediction: baseline vs +specificity / +text among blind-public firms.
4. Construct validity: D* PPV by anchor type.
5. Boundary: no market reaction / no opportunism consequence, reported as disciplined nulls or appendix if needed.

## 8. Recommended integrated storyline if gates only partly pass

This is now the live branch if D* is acceptable:

```text
This becomes a disclosure-measurement paper, not a predictive model paper.
```

Working claim:

```text
Concrete GenAI Q&A responses are associated with later observable AI-action anchors,
but their deployable out-of-sample prediction value is limited.
```

This is still potentially useful, but it is a smaller paper. It should emphasize measurement validity, sample construction, and administrative truth data, not forecasting performance.

## 9. Stop rules

Stop T05 prediction work if any of the following happens:

- D* PPV says CAC/hiring/two-anchor do not represent real AI action well enough;
- the next move would be another consequence Y, another CAR rescue, or another model-tuning loop.

## 10. Current recommendation

Do one bounded cleanup:

```text
D* manual construct validity
```

If D* passes, integrate T05 as a bounded prediction / measurement paper with an AMBER forecasting claim.

If D* fails, stop spending main effort on T05 and preserve it as a data asset plus methodological appendix for future narrower topics.

## 11. File map

| purpose | file |
|---|---|
| current project README | `README.md` |
| current rules | `CLAUDE.md` |
| canonical 2026-06-20 current summary | `codex_handoff/qa_text_prediction/05_t05_current_results_summary_20260620.md` |
| v85 company-side gate | `codex_handoff/market_recognition_ajg3/03_company_truth_minimal_gate_findings_20260618.md` |
| v86 original prediction battery | `codex_handoff/qa_text_prediction/02_v86_findings_20260620.md` |
| v86b revised blind-public findings | `codex_handoff/qa_text_prediction/04_v86b_findings_20260620.md` |
| v87 insider-selling findings | `codex_handoff/talk_no_walk_opportunism/02_announcement_talk_no_walk_insider_findings_20260621.md` |
| v88 original handoff | `codex_handoff/qa_text_prediction/06_handoff_v88_cac_hardclean_merge_and_oof_recompute_20260621.md` |
| v88 hard-clean findings | `codex_handoff/qa_text_prediction/07_v88_findings_20260621.md` |
| v88 output directory | `results/v88_cac_hardclean_merge_20260621/` |
| CAC refresh | `data/interim/cac_all_filing_records_refresh_20260617.csv` |
| D* workbench | `results/v85_company_truth_minimal_gate_20260618/qa_v85_construct_validity_workbench_20260618.csv` |
