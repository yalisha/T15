# T05 v83 focal market-recognition decisive test findings

## Verdict

**NO_PASS.** Does not meet v3 decisive line: contemporaneous CAR cannot pass; core post-event drift/reversal is missing, underpowered, or inconsistent across MM/MA.

This run follows handoff v3: `CAR[0,+1]` is treated only as the market-noticing / information-content precondition. The decisive evidence must come from post-event drift or reversal in `CAR[+2,+20]`, with market-model and market-adjusted CARs aligned.

## Inputs and Event Construction

- QA panel: `results/v11_consolidated_dataset_20260615/qa_v11_consolidated_analysis_panel_20260615.csv.gz`
- Returns: `results/v6_supplement_market_model_placebo_20260524/stock_returns_with_market_model_params.csv`
- Announcement contamination flags: `results/v6_announcement_clean_checks_20260524/announcement_stock_day_flags_2023_2026.csv.gz`
- Disclosure event date: company answer date, using `event_date` from v11.
- Firm-day merge: max tier / max `commit_ord`; T1 is the omitted baseline in tier regressions.
- Main sample discipline: `dedup30_keep == 1`; first-firm-event and full firm-day counts are reported for audit.

| sample | events | firms | dates | T0 | T1 | T2 | T3 | realized_cac_new_no_prior | not_observed_multi_anchor | mean_car_mm_0_p1 | mean_car_mm_p2_p20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all_firm_day | 5673 | 1770 | 787 | 985 | 760 | 1663 | 2265 | 309 | 865 | 0.0029 | -0.0179 |
| dedup30 | 4346 | 1770 | 763 | 847 | 593 | 1269 | 1637 | 188 | 687 | 0.0030 | -0.0152 |
| first_firm_event | 1770 | 1770 | 431 | 560 | 297 | 537 | 376 | 23 | 364 | 0.0055 | -0.0079 |
| dedup30_mm_car01 | 4081 | 1631 | 758 | 785 | 537 | 1193 | 1566 | 175 | 645 | 0.0030 | -0.0152 |
| dedup30_truth_complete_mm_car01_p2p20 | 2203 | 909 | 465 | 422 | 294 | 714 | 773 | 175 | 645 | 0.0037 | -0.0110 |
| dedup30_clean_0_20_truth_complete | 443 | 312 | 224 | 89 | 58 | 134 | 162 | 33 | 142 | 0.0013 | -0.0125 |
| dedup30_clean_0_20_truth_complete_no_limit | 384 | 280 | 207 | 79 | 49 | 116 | 140 | 29 | 117 | -0.0012 | -0.0233 |

## CAR and Coverage Audit

Market-model AR uses the existing rolling file:

```text
AR_i,d = R_i,d - (alpha_i + beta_i * R_m,d)
```

The source file was built with a 200 trading-day rolling estimation window, minimum 120 observations, and a pre-event skip. Market-adjusted CAR is reported as a joint main specification because GenAI concept-stock beta can drift quickly.

| window | events | mm_nonmissing | ma_nonmissing | mm_nonmissing_rate | ma_nonmissing_rate | normal_trading_rate | limit_hit_rate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| m1_p1 | 5673 | 5324 | 5459 | 0.9385 | 0.9623 | 0.9843 | 0.0571 |
| 0_p1 | 5673 | 5325 | 5462 | 0.9387 | 0.9628 | 0.9848 | 0.0392 |
| 0_p3 | 5673 | 5321 | 5458 | 0.9380 | 0.9621 | 0.9841 | 0.0681 |
| p2_p20 | 5673 | 5239 | 5374 | 0.9235 | 0.9473 | 0.9680 | 0.2104 |
| p2_p60 | 5673 | 5106 | 5230 | 0.9001 | 0.9219 | 0.9378 | 0.4118 |

## Event-Date Concentration

Two-way firm x event-trading-date clustered SE is required and used in all tables below. Calendar-time portfolio diagnostics are also saved.

| event_trade_date_str | events | firms | T3 | event_share | cum_event_share |
| --- | --- | --- | --- | --- | --- |
| 2025-02-10 | 56 | 56 | 15 | 0.0129 | 0.0129 |
| 2025-03-10 | 43 | 43 | 9 | 0.0099 | 0.0228 |
| 2025-02-07 | 41 | 41 | 9 | 0.0094 | 0.0322 |
| 2025-02-18 | 39 | 39 | 13 | 0.0090 | 0.0412 |
| 2025-03-11 | 37 | 37 | 13 | 0.0085 | 0.0497 |
| 2025-02-14 | 36 | 36 | 13 | 0.0083 | 0.0580 |
| 2025-02-20 | 36 | 36 | 12 | 0.0083 | 0.0663 |
| 2025-02-13 | 35 | 35 | 10 | 0.0081 | 0.0743 |
| 2025-03-12 | 35 | 35 | 10 | 0.0081 | 0.0824 |
| 2025-02-21 | 34 | 34 | 15 | 0.0078 | 0.0902 |

## Contamination and Limit Audit

| metric | value |
| --- | --- |
| announcement_flags_available | 1 |
| announcement_flags_min_date | 2023-01-01 |
| announcement_flags_max_date | 2026-05-25 |
| short_ann_coverage_rate | 0.9970 |
| long_ann_coverage_rate | 0.9972 |
| short_cleaning_ann_rate | 0.1484 |
| long_cleaning_ann_rate | 0.7146 |
| full_0_20_clean_sample_events | 1422 |

| tier | events | limit_hit_0_p1_rate | limit_hit_p2_p20_rate | non_normal_0_p1_rate | mean_car_mm_0_p1 | mean_car_mm_0_p3 |
| --- | --- | --- | --- | --- | --- | --- |
| T0 | 985 | 0.0540 | 0.2288 | 0.0275 | 0.0024 | 0.0034 |
| T1 | 760 | 0.0403 | 0.2211 | 0.0167 | 0.0006 | -0.0007 |
| T2 | 1663 | 0.0374 | 0.2156 | 0.0112 | 0.0028 | 0.0064 |
| T3 | 2265 | 0.0337 | 0.1951 | 0.0123 | 0.0039 | 0.0044 |

## Truth Labels

CAC is used as the primary hard realized-after anchor. Patent in a 12-month window is explicitly not used as a primary realized-after anchor because disclosure/publication lag makes it mechanically unsuitable. `verified_none_observed_12m` means only “no observed CAC/hiring/walk anchor in the current files,” not false/washing/no capability.

| metric | value |
| --- | --- |
| window_complete_12m_events | 3188 |
| future_cac_any_12m_events | 623 |
| realized_after_t_cac_new_no_prior_cac_12m_events | 309 |
| future_ai_hiring_any_12m_events | 2744 |
| future_genai_hiring_any_12m_events | 1786 |
| future_walk_any_12m_events | 3025 |
| future_ai_patent_any_12m_events_not_used | 67 |
| verified_none_observed_12m_events | 865 |
| public_at_t_multi_anchor_rate | 0.9773 |
| patent_12m_policy | not used as realized-after primary anchor; public/prior only |

## Cell Counts and MDE

| panel | tier | events | realized_cac_new_no_prior | not_observed_cac_12m | verified_none_observed_multi_anchor_12m | mean_car_mm_0_p1 | mean_car_mm_p2_p20 | contrast | outcome | n1 | n0 | mean1 | mean0 | diff | mde_80_5pct | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| tier_x_truth | T0 | 422.0000 | 7.0000 | 413.0000 | 180.0000 | 0.0033 | -0.0213 |  |  |  |  |  |  |  |  |  |
| tier_x_truth | T1 | 294.0000 | 11.0000 | 277.0000 | 95.0000 | -0.0007 | -0.0124 |  |  |  |  |  |  |  |  |  |
| tier_x_truth | T2 | 714.0000 | 46.0000 | 658.0000 | 223.0000 | 0.0041 | -0.0072 |  |  |  |  |  |  |  |  |  |
| tier_x_truth | T3 | 773.0000 | 111.0000 | 622.0000 | 147.0000 | 0.0052 | -0.0084 |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | within_T3_realized_cac_new_vs_not | car_mm_0_p1 | 111.0000 | 662.0000 | 0.0002 | 0.0060 | -0.0058 | 0.0169 | ok |
|  |  |  |  |  |  |  |  | within_T3_not_observed_cac_vs_observed | car_mm_0_p1 | 622.0000 | 151.0000 | 0.0066 | -0.0009 | 0.0076 | 0.0140 | ok |
|  |  |  |  |  |  |  |  | T3_vs_nonT3 | car_mm_0_p1 | 773.0000 | 1430.0000 | 0.0052 | 0.0029 | 0.0023 | 0.0071 | ok |
|  |  |  |  |  |  |  |  | within_T3_realized_cac_new_vs_not | car_mm_p2_p20 | 111.0000 | 662.0000 | -0.0103 | -0.0081 | -0.0021 | 0.0416 | ok |
|  |  |  |  |  |  |  |  | within_T3_not_observed_cac_vs_observed | car_mm_p2_p20 | 622.0000 | 151.0000 | -0.0095 | -0.0039 | -0.0056 | 0.0344 | ok |
|  |  |  |  |  |  |  |  | T3_vs_nonT3 | car_mm_p2_p20 | 773.0000 | 1430.0000 | -0.0084 | -0.0125 | 0.0040 | 0.0176 | ok |
|  |  |  |  |  |  |  |  | within_T3_realized_cac_new_vs_not | car_ma_p2_p20 | 111.0000 | 662.0000 | 0.0086 | 0.0098 | -0.0012 | 0.0409 | ok |
|  |  |  |  |  |  |  |  | within_T3_not_observed_cac_vs_observed | car_ma_p2_p20 | 622.0000 | 151.0000 | 0.0095 | 0.0105 | -0.0010 | 0.0344 | ok |
|  |  |  |  |  |  |  |  | T3_vs_nonT3 | car_ma_p2_p20 | 773.0000 | 1430.0000 | 0.0097 | 0.0061 | 0.0036 | 0.0177 | ok |

## Main Regressions

| spec | sample | outcome | term | coef | se_two_way_firm_date | p_two_way | n | firms | event_dates | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A_precondition_tier_dummies_T1_omitted | dedup30_full | car_mm_0_p1 | tier_T3 | 0.0024 | 0.0029 | 0.4185 | 4070 | 1628 | 758 | ok |
| A_precondition_tier_dummies_T1_omitted | dedup30_full | car_ma_0_p1 | tier_T3 | 0.0027 | 0.0029 | 0.3603 | 4099 | 1634 | 758 | ok |
| A_precondition_tier_dummies_T1_omitted | dedup30_full | car_mm_0_p3 | tier_T3 | 0.0068 | 0.0040 | 0.0884 | 4069 | 1628 | 757 | ok |
| A_precondition_tier_dummies_T1_omitted | dedup30_full | car_ma_0_p3 | tier_T3 | 0.0076 | 0.0040 | 0.0567 | 4098 | 1634 | 757 | ok |
| A_precondition_tier_dummies_T1_omitted | dedup30_short_clean | car_mm_0_p1 | tier_T3 | 0.0043 | 0.0028 | 0.1213 | 3437 | 1492 | 724 | ok |
| A_precondition_tier_dummies_T1_omitted | dedup30_short_clean | car_ma_0_p1 | tier_T3 | 0.0049 | 0.0028 | 0.0812 | 3464 | 1499 | 724 | ok |
| A_precondition_tier_dummies_T1_omitted | dedup30_short_clean | car_mm_0_p3 | tier_T3 | 0.0088 | 0.0037 | 0.0178 | 3436 | 1492 | 723 | ok |
| A_precondition_tier_dummies_T1_omitted | dedup30_short_clean | car_ma_0_p3 | tier_T3 | 0.0095 | 0.0037 | 0.0090 | 3463 | 1499 | 723 | ok |
| A_precondition_tier_dummies_T1_omitted | dedup30_short_clean_no_limit | car_mm_0_p1 | tier_T3 | 0.0039 | 0.0024 | 0.1056 | 3335 | 1466 | 718 | ok |
| A_precondition_tier_dummies_T1_omitted | dedup30_short_clean_no_limit | car_ma_0_p1 | tier_T3 | 0.0043 | 0.0024 | 0.0643 | 3361 | 1473 | 718 | ok |
| A_precondition_tier_dummies_T1_omitted | dedup30_short_clean_no_limit | car_mm_0_p3 | tier_T3 | 0.0092 | 0.0035 | 0.0086 | 3334 | 1466 | 717 | ok |
| A_precondition_tier_dummies_T1_omitted | dedup30_short_clean_no_limit | car_ma_0_p3 | tier_T3 | 0.0099 | 0.0034 | 0.0036 | 3360 | 1473 | 717 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_dedup30_full | car_mm_p2_p20 | tier_T3 | -0.0024 | 0.0076 | 0.7517 | 2194 | 906 | 465 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_dedup30_full | car_mm_p2_p20 | T3_x_realized_cac_new | 0.0004 | 0.0242 | 0.9855 | 2194 | 906 | 465 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_dedup30_full | car_mm_p2_p20 | tier_T3 | -0.0046 | 0.0188 | 0.8068 | 2194 | 906 | 465 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_dedup30_full | car_mm_p2_p20 | T3_x_not_observed_cac | 0.0026 | 0.0199 | 0.8942 | 2194 | 906 | 465 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_dedup30_full | car_ma_p2_p20 | tier_T3 | -0.0023 | 0.0077 | 0.7636 | 2194 | 906 | 465 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_dedup30_full | car_ma_p2_p20 | T3_x_realized_cac_new | 0.0032 | 0.0247 | 0.8983 | 2194 | 906 | 465 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_dedup30_full | car_ma_p2_p20 | tier_T3 | 0.0005 | 0.0188 | 0.9785 | 2194 | 906 | 465 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_dedup30_full | car_ma_p2_p20 | T3_x_not_observed_cac | -0.0027 | 0.0196 | 0.8894 | 2194 | 906 | 465 | ok |
| B2_short_reaction_T3_x_not_observed_cac_info_only | truth_complete_dedup30_full | car_mm_0_p1 | tier_T3 | 0.0018 | 0.0052 | 0.7289 | 2194 | 906 | 465 | ok |
| B2_short_reaction_T3_x_not_observed_cac_info_only | truth_complete_dedup30_full | car_mm_0_p1 | T3_x_not_observed_cac | 0.0022 | 0.0064 | 0.7351 | 2194 | 906 | 465 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_clean_0_20 | car_mm_p2_p20 | tier_T3 | 0.0216 | 0.0133 | 0.1032 | 441 | 310 | 223 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_clean_0_20 | car_mm_p2_p20 | T3_x_realized_cac_new | -0.0091 | 0.0398 | 0.8188 | 441 | 310 | 223 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_clean_0_20 | car_mm_p2_p20 | tier_T3 | 0.0092 | 0.0301 | 0.7603 | 441 | 310 | 223 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_clean_0_20 | car_mm_p2_p20 | T3_x_not_observed_cac | 0.0138 | 0.0343 | 0.6880 | 441 | 310 | 223 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_clean_0_20 | car_ma_p2_p20 | tier_T3 | 0.0174 | 0.0129 | 0.1768 | 441 | 310 | 223 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_clean_0_20 | car_ma_p2_p20 | T3_x_realized_cac_new | 0.0111 | 0.0355 | 0.7546 | 441 | 310 | 223 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_clean_0_20 | car_ma_p2_p20 | tier_T3 | 0.0302 | 0.0281 | 0.2830 | 441 | 310 | 223 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_clean_0_20 | car_ma_p2_p20 | T3_x_not_observed_cac | -0.0126 | 0.0313 | 0.6874 | 441 | 310 | 223 | ok |
| B2_short_reaction_T3_x_not_observed_cac_info_only | truth_complete_clean_0_20 | car_mm_0_p1 | tier_T3 | 0.0035 | 0.0136 | 0.7975 | 441 | 310 | 223 | ok |
| B2_short_reaction_T3_x_not_observed_cac_info_only | truth_complete_clean_0_20 | car_mm_0_p1 | T3_x_not_observed_cac | 0.0052 | 0.0153 | 0.7323 | 441 | 310 | 223 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_clean_0_20_no_limit | car_mm_p2_p20 | tier_T3 | 0.0155 | 0.0122 | 0.2043 | 383 | 279 | 206 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_clean_0_20_no_limit | car_mm_p2_p20 | T3_x_realized_cac_new | -0.0257 | 0.0431 | 0.5520 | 383 | 279 | 206 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_clean_0_20_no_limit | car_mm_p2_p20 | tier_T3 | -0.0089 | 0.0315 | 0.7787 | 383 | 279 | 206 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_clean_0_20_no_limit | car_mm_p2_p20 | T3_x_not_observed_cac | 0.0254 | 0.0367 | 0.4890 | 383 | 279 | 206 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_clean_0_20_no_limit | car_ma_p2_p20 | tier_T3 | 0.0105 | 0.0117 | 0.3708 | 383 | 279 | 206 | ok |
| B1_post_event_drift_T3_x_realized_cac_new | truth_complete_clean_0_20_no_limit | car_ma_p2_p20 | T3_x_realized_cac_new | -0.0007 | 0.0359 | 0.9837 | 383 | 279 | 206 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_clean_0_20_no_limit | car_ma_p2_p20 | tier_T3 | 0.0147 | 0.0276 | 0.5949 | 383 | 279 | 206 | ok |
| B2_reversal_T3_x_not_observed_cac | truth_complete_clean_0_20_no_limit | car_ma_p2_p20 | T3_x_not_observed_cac | -0.0049 | 0.0321 | 0.8783 | 383 | 279 | 206 | ok |

## Prior-Footprint Nested Specs

| spec | sample | outcome | term | coef | se_two_way_firm_date | p_two_way | n | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nested1_fe_only | dedup30_full | car_mm_0_p1 | tier_T3 | 0.0036 | 0.0019 | 0.0619 | 4081 | ok |
| nested2_fundamentals | dedup30_full | car_mm_0_p1 | tier_T3 | 0.0040 | 0.0020 | 0.0399 | 4070 | ok |
| nested3_prior_footprint | dedup30_full | car_mm_0_p1 | tier_T3 | 0.0040 | 0.0020 | 0.0391 | 4070 | ok |
| nested4_attention_history | dedup30_full | car_mm_0_p1 | tier_T3 | 0.0024 | 0.0020 | 0.2219 | 4070 | ok |

## Calendar-Time Portfolios

| outcome | contrast | date_portfolios | mean_diff | p | mean_events_per_date |
| --- | --- | --- | --- | --- | --- |
| car_mm_0_p1 | T3_minus_nonT3 | 271 | 0.0041 | 0.1725 | 6.6273 |
| car_mm_0_p1 | T3_realized_cac_new_minus_T3_not_observed_cac | 62 | 0.0001 | 0.9858 | 7.2258 |
| car_ma_0_p1 | T3_minus_nonT3 | 277 | 0.0036 | 0.2320 | 6.7690 |
| car_ma_0_p1 | T3_realized_cac_new_minus_T3_not_observed_cac | 63 | 0.0005 | 0.9530 | 7.4127 |
| car_mm_p2_p20 | T3_minus_nonT3 | 271 | 0.0082 | 0.2529 | 6.6310 |
| car_mm_p2_p20 | T3_realized_cac_new_minus_T3_not_observed_cac | 62 | -0.0100 | 0.6103 | 7.2258 |
| car_ma_p2_p20 | T3_minus_nonT3 | 277 | 0.0118 | 0.0862 | 6.7690 |
| car_ma_p2_p20 | T3_realized_cac_new_minus_T3_not_observed_cac | 63 | -0.0029 | 0.8711 | 7.4127 |

## Gate Checklist

| gate_item | status | detail |
| --- | --- | --- |
| CAR coverage auditable | pass | Market-model and market-adjusted CARs built from rolling alpha/beta return file. |
| Event-date clustering handled | pass | All reported regressions use firm x event-trading-date two-way clustered SE; calendar-time portfolio table also saved. |
| Clean contamination sample available | pass | truth-complete clean 0-20 sample events=443. |
| Cell count/MDE adequate for core heterogeneity | pass | T3 realized-after-CAC-new cell must be large enough before interpreting nulls. |
| A precondition: short-window tier response | fail | MM T3 coef=0.0024, p=0.4185; MA sign=0.0027. |
| B1 core: T3 x realized-after CAC-new drift | fail | MM coef=-0.0091, p=0.8188; MA sign=0.0111. |
| B2 core: T3 not-observed reversal | fail | Short sign=0.0052; drift MM coef=0.0138, p=0.6880; MA sign=-0.0126. |
| Date concentration diagnostic | reported | Top 10 event trading dates share=0.0902. |
| overall_v83_gate | NO_PASS | Does not meet v3 decisive line: contemporaneous CAR cannot pass; core post-event drift/reversal is missing, underpowered, or inconsistent across MM/MA. |

## Interpretation

- If A passes but B1/B2 fails, the evidence is only “the market reacted to more concrete disclosure,” not “investors identified credible disclosure ex ante.”
- If B1/B2 is insignificant but cell/MDE is weak, treat the result as underpowered rather than evidence of no market discrimination.
- If clean-sample results differ from full-sample results, the contaminated full sample cannot be used to pass the gate.
- This design has year-month FE, so it identifies relative discrimination within GenAI disclosure waves; it does not test whether the aggregate GenAI narrative was a market bubble.

## Output Files

- `results/v83_focal_market_recognition_20260618/qa_v83_event_panel_20260618.csv`
- `results/v83_focal_market_recognition_20260618/qa_v83_car_event_panel_20260618.csv`
- `results/v83_focal_market_recognition_20260618/qa_v83_regressions_20260618.csv`
- `results/v83_focal_market_recognition_20260618/qa_v83_gate_decision_20260618.csv`
