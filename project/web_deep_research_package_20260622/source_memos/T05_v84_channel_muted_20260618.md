# T05 v84 null diagnostics findings

## Verdict

**CHANNEL_MUTED.** CAR instrument is able to detect other announcement reactions, but investor-interaction GenAI QA itself is weakly priced; market-discrimination story should not be revived.

This run happens before opening the second handoff. It does not try to rescue v83. It asks whether v83's null means the QA channel is muted, the market prices generic GenAI talk but not credibility, or the CAR pipeline is not measuring reactions.

## Diagnostic 1: Pooled QA Reaction

| sample | outcome | mean | date_portfolio_p | n | firms | event_dates | median | positive_share |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qa_dedup30_full | car_mm_0_p1 | 0.0030 | 0.3115 | 4081 | 1631 | 758 | -0.0018 | 0.4759 |
| qa_dedup30_full | car_ma_0_p1 | 0.0060 | 0.0086 | 4165 | 1659 | 763 | -0.0000 | 0.4994 |
| qa_dedup30_full | car_mm_0_p3 | 0.0046 | 0.1975 | 4080 | 1631 | 757 | -0.0028 | 0.4757 |
| qa_dedup30_full | car_ma_0_p3 | 0.0097 | 0.0029 | 4164 | 1659 | 762 | -0.0005 | 0.4959 |
| qa_dedup30_short_clean | car_mm_0_p1 | 0.0016 | 0.9189 | 3446 | 1494 | 724 | -0.0022 | 0.4687 |
| qa_dedup30_short_clean | car_ma_0_p1 | 0.0046 | 0.0861 | 3520 | 1524 | 728 | -0.0005 | 0.4932 |
| qa_dedup30_short_clean | car_mm_0_p3 | 0.0035 | 0.2652 | 3445 | 1494 | 723 | -0.0029 | 0.4720 |
| qa_dedup30_short_clean | car_ma_0_p3 | 0.0087 | 0.0059 | 3519 | 1524 | 727 | -0.0003 | 0.4967 |
| qa_dedup30_short_clean_no_limit | car_mm_0_p1 | -0.0012 | 0.0622 | 3342 | 1467 | 718 | -0.0027 | 0.4593 |
| qa_dedup30_short_clean_no_limit | car_ma_0_p1 | 0.0018 | 0.9797 | 3415 | 1497 | 722 | -0.0011 | 0.4846 |
| qa_dedup30_short_clean_no_limit | car_mm_0_p3 | 0.0001 | 0.7055 | 3341 | 1467 | 717 | -0.0037 | 0.4627 |
| qa_dedup30_short_clean_no_limit | car_ma_0_p3 | 0.0053 | 0.1448 | 3414 | 1497 | 721 | -0.0013 | 0.4883 |

## Diagnostic 2: Positive Controls

Formal GenAI announcements are a direct signed GenAI control. Earnings/material announcements are used as absolute-response controls against same-firm shifted pseudo dates, because signed mean reactions can cancel good and bad news.

| sample | metric | outcome | mean | p_naive | date_portfolio_p | n | firms | event_dates | median | positive_share |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| formal_genai_announcement | signed_mean | car_mm_0_p1 | 0.0053 | 0.7334 | 0.7334 | 20 | 15 | 20 | -0.0104 | 0.4000 |
| formal_genai_announcement | signed_mean | car_ma_0_p1 | 0.0083 | 0.5928 | 0.5928 | 20 | 15 | 20 | -0.0139 | 0.4000 |
| formal_genai_announcement | signed_mean | car_mm_0_p3 | -0.0045 | 0.8392 | 0.8392 | 20 | 15 | 20 | -0.0101 | 0.4000 |
| formal_genai_announcement | signed_mean | car_ma_0_p3 | 0.0036 | 0.8691 | 0.8691 | 20 | 15 | 20 | -0.0056 | 0.4500 |
| formal_genai_announcement_no_limit | signed_mean | car_mm_0_p1 | -0.0139 | 0.2358 | 0.2358 | 17 | 14 | 17 | -0.0178 | 0.2941 |
| formal_genai_announcement_no_limit | signed_mean | car_ma_0_p1 | -0.0120 | 0.2633 | 0.2633 | 17 | 14 | 17 | -0.0173 | 0.2941 |
| formal_genai_announcement_no_limit | signed_mean | car_mm_0_p3 | -0.0256 | 0.2562 | 0.2562 | 17 | 14 | 17 | -0.0153 | 0.2941 |
| formal_genai_announcement_no_limit | signed_mean | car_ma_0_p3 | -0.0184 | 0.3846 | 0.3846 | 17 | 14 | 17 | -0.0171 | 0.3529 |
| earnings_announcement_minus_pseudo | absolute_event_minus_pseudo | car_mm_0_p1 | 0.0141 | 0.0000 |  | 6667 | 1582 | 484 | 0.0084 | 0.6243 |
| earnings_announcement_minus_pseudo | absolute_event_minus_pseudo | car_ma_0_p1 | 0.0165 | 0.0000 |  | 6735 | 1582 | 484 | 0.0085 | 0.6197 |
| earnings_announcement_minus_pseudo | absolute_event_minus_pseudo | car_mm_0_p3 | 0.0177 | 0.0000 |  | 6667 | 1582 | 484 | 0.0094 | 0.5962 |
| earnings_announcement_minus_pseudo | absolute_event_minus_pseudo | car_ma_0_p3 | 0.0206 | 0.0000 |  | 6735 | 1582 | 484 | 0.0098 | 0.5987 |
| material_announcement_minus_pseudo | absolute_event_minus_pseudo | car_mm_0_p1 | 0.0024 | 0.0000 |  | 83073 | 1768 | 788 | 0.0012 | 0.5225 |
| material_announcement_minus_pseudo | absolute_event_minus_pseudo | car_ma_0_p1 | 0.0025 | 0.0000 |  | 83599 | 1768 | 788 | 0.0013 | 0.5238 |
| material_announcement_minus_pseudo | absolute_event_minus_pseudo | car_mm_0_p3 | 0.0033 | 0.0000 |  | 83071 | 1768 | 788 | 0.0015 | 0.5205 |
| material_announcement_minus_pseudo | absolute_event_minus_pseudo | car_ma_0_p3 | 0.0035 | 0.0000 |  | 83597 | 1768 | 788 | 0.0017 | 0.5230 |

## Diagnostic 3: Interaction Cell Power

The main question is not total clean sample size, but the clean T3 x realized-after-CAC-new cell and the regression interaction MDE.

| sample | contrast | outcome | term | n1 | n0 | diff | simple_mde_80_5pct | se_two_way_firm_date | regression_mde_approx_2p8_se | n_reg | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| truth_complete_clean_0_20 | within_T3_realized_cac_new_vs_other | car_mm_p2_p20 |  | 22.0000 | 140.0000 | -0.0034 | 0.0798 |  |  |  | ok |
| truth_complete_clean_0_20 | within_T3_realized_cac_new_vs_other | car_ma_p2_p20 |  | 22.0000 | 140.0000 | 0.0018 | 0.0749 |  |  |  | ok |
| truth_complete_clean_0_20_no_limit | within_T3_realized_cac_new_vs_other | car_mm_p2_p20 |  | 19.0000 | 121.0000 | -0.0179 | 0.0620 |  |  |  | weak_cell |
| truth_complete_clean_0_20_no_limit | within_T3_realized_cac_new_vs_other | car_ma_p2_p20 |  | 19.0000 | 121.0000 | -0.0109 | 0.0564 |  |  |  | weak_cell |
| truth_complete_clean_0_20 | regression_interaction_mde | car_mm_p2_p20 | T3_x_realized_cac_new |  |  |  |  | 0.0398 | 0.1114 | 441.0000 | ok |
| truth_complete_clean_0_20 | regression_interaction_mde | car_mm_p2_p20 | T3_x_not_observed_cac |  |  |  |  | 0.0343 | 0.0961 | 441.0000 | ok |
| truth_complete_clean_0_20 | regression_interaction_mde | car_ma_p2_p20 | T3_x_realized_cac_new |  |  |  |  | 0.0355 | 0.0993 | 441.0000 | ok |
| truth_complete_clean_0_20 | regression_interaction_mde | car_ma_p2_p20 | T3_x_not_observed_cac |  |  |  |  | 0.0313 | 0.0876 | 441.0000 | ok |
| truth_complete_clean_0_20_no_limit | regression_interaction_mde | car_mm_p2_p20 | T3_x_realized_cac_new |  |  |  |  | 0.0431 | 0.1208 | 383.0000 | ok |
| truth_complete_clean_0_20_no_limit | regression_interaction_mde | car_mm_p2_p20 | T3_x_not_observed_cac |  |  |  |  | 0.0367 | 0.1027 | 383.0000 | ok |
| truth_complete_clean_0_20_no_limit | regression_interaction_mde | car_ma_p2_p20 | T3_x_realized_cac_new |  |  |  |  | 0.0359 | 0.1005 | 383.0000 | ok |
| truth_complete_clean_0_20_no_limit | regression_interaction_mde | car_ma_p2_p20 | T3_x_not_observed_cac |  |  |  |  | 0.0321 | 0.0899 | 383.0000 | ok |

## Decision

| diagnostic | status | detail |
| --- | --- | --- |
| pooled_QA_reaction | muted_or_weak_channel | QA CAR[0,+1] MM mean=0.0030, date-p=0.3115; clean CAR[0,+3] MM mean=0.0035, date-p=0.2652. |
| positive_control | pipeline_can_detect_reaction | formal signed control pass=False; announcement abs-vs-pseudo pass=True. |
| interaction_power | B1_clean_interaction_underpowered | clean T3 x realized-new-CAC cell n=22; regression MDE about 0.1114 CAR. |
| overall_v84 | CHANNEL_MUTED | CAR instrument is able to detect other announcement reactions, but investor-interaction GenAI QA itself is weakly priced; market-discrimination story should not be revived. |

## Output Files

- `results/v84_null_diagnostics_20260618/qa_v84_pooled_qa_reaction_20260618.csv`
- `results/v84_null_diagnostics_20260618/qa_v84_positive_controls_20260618.csv`
- `results/v84_null_diagnostics_20260618/qa_v84_interaction_power_20260618.csv`
- `results/v84_null_diagnostics_20260618/qa_v84_null_diagnostic_decision_20260618.csv`
- `results/v84_null_diagnostics_20260618/qa_v84_positive_control_car_panel_20260618.csv`
