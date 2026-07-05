# v88 hard-clean CAC merge and OOF recompute findings（2026-06-21）

## 0. 判定

- **当前 v88 gate：AMBER_DESCRIPTIVE。**
- v88 完成了 CAC refresh hard-clean merge，不再使用 v11 临时 alias 作为主 CAC Y。
- 本轮仍是 predictive / descriptive gate，不是因果设计；D* 人工构念效度仍未完成。

## 1. Gate Decision

| gate | status | evidence |
|---|---|---|
| hard_clean_merge | PASS | main old alias CAC=579, v88 hard-clean CAC=574; zero-core old=86, hard=85 |
| type_proxy_direction_hardclean | PASS_DIRECTION | positive hard-clean CAC coefficient in focused prior+attention specs: 4/4 samples (main_clean_complete12_excl_t0walk;never_announced_complete12;zero_prior_core_complete12;no_prior_cac_complete12) |
| oof_incremental_prediction_hardclean | MIXED_WEAK | firm5fold ΔPR-AUC old/new: never 0.0111/0.0083, zero-core 0.0025/0.0012; time ΔPR-AUC new: never 0.0108, zero-core 0.0033 |
| overall_v88_gate1_hardclean_oof | AMBER_DESCRIPTIVE | hard-clean merge passed; type status=PASS_DIRECTION; OOF status=MIXED_WEAK; manual D* construct-validity gate remains separate and not completed here |
| construct_validity_D_star | STILL_REQUIRED_GATE2 | v88 only resolves CAC hard-clean merge and OOF recompute; 60-100 manual D* PPV is still required before publication claims. |

## 2. Old Alias vs Hard-Clean CAC

| sample | old_alias | new_hardclean | rows | old_alias_events | new_hardclean_events | softbridge_events | hard_with_ocr_events | old_minus_new_events | new_not_old_events | old_not_new_events |
|---|---|---|---|---|---|---|---|---|---|---|
| all_v85_events | total | total | 8000 | 935.0000 | 908.0000 | 938.0000 | 908.0000 | 27.0000 | 4.0000 | 31.0000 |
| window_complete12 | total | total | 4615 | 661.0000 | 655.0000 | 663.0000 | 655.0000 | 6.0000 | 3.0000 | 9.0000 |
| main_clean_complete12 | total | total | 3562 | 579.0000 | 574.0000 | 580.0000 | 574.0000 | 5.0000 | 2.0000 | 7.0000 |
| never_announced_main | total | total | 3211 | 386.0000 | 382.0000 | 388.0000 | 382.0000 | 4.0000 | 2.0000 | 6.0000 |
| zero_prior_core_main | total | total | 1826 | 86.0000 | 85.0000 | 86.0000 | 85.0000 | 1.0000 | 0.0000 | 1.0000 |

## 3. Sample Audit

| sample | rows | firms | T3_rows | cac_alias_forward_12m_events | cac_hard_verified_clean_forward_12m_events | verified_minimal_any_alias_events | verified_minimal_any_events | strict_forward_genai_hiring_growth_12m_events |
|---|---|---|---|---|---|---|---|---|
| main_clean_complete12_excl_t0walk | 3562 | 926 | 1350 | 579 | 574 | 1344 | 1342 | 1080 |
| full_complete12_with_t0walk | 3815 | 985 | 1351 | 598 | 593 | 1401 | 1399 | 1127 |
| never_announced_complete12 | 3211 | 913 | 1160 | 386 | 382 | 1102 | 1101 | 900 |
| zero_prior_core_complete12 | 1826 | 682 | 544 | 86 | 85 | 398 | 397 | 353 |
| zero_prior_full_complete12 | 61 | 35 | 9 | 2 | 2 | 11 | 11 | 11 |
| no_prior_cac_complete12 | 3329 | 924 | 1206 | 407 | 403 | 1155 | 1154 | 957 |

## 4. Type-Proxy Regressions

Spec shown below: LPM, firm-clustered SE, controls = fundamentals + prior footprint + answer length, FE = industry + question_month.

| sample | outcome | model | term | n | events | coef | se | z_or_t | p_value_normal | status |
|---|---|---|---|---|---|---|---|---|---|---|
| main_clean_complete12_excl_t0walk | cac_alias_forward_12m | commit_ord | commit_ord | 3459 | 546 | 0.0138 | 0.0065 | 2.1089 | 0.0349 | ok |
| main_clean_complete12_excl_t0walk | cac_alias_forward_12m | tier_T3 | tier_T3 | 3459 | 546 | 0.0322 | 0.0160 | 2.0170 | 0.0437 | ok |
| never_announced_complete12 | cac_alias_forward_12m | commit_ord | commit_ord | 3108 | 353 | 0.0145 | 0.0064 | 2.2664 | 0.0234 | ok |
| never_announced_complete12 | cac_alias_forward_12m | tier_T3 | tier_T3 | 3108 | 353 | 0.0280 | 0.0145 | 1.9248 | 0.0543 | ok |
| no_prior_cac_complete12 | cac_alias_forward_12m | commit_ord | commit_ord | 3231 | 374 | 0.0121 | 0.0066 | 1.8351 | 0.0665 | ok |
| no_prior_cac_complete12 | cac_alias_forward_12m | tier_T3 | tier_T3 | 3231 | 374 | 0.0266 | 0.0150 | 1.7765 | 0.0756 | ok |
| zero_prior_core_complete12 | cac_alias_forward_12m | commit_ord | commit_ord | 1789 | 86 | 0.0193 | 0.0086 | 2.2359 | 0.0254 | ok |
| zero_prior_core_complete12 | cac_alias_forward_12m | tier_T3 | tier_T3 | 1789 | 86 | 0.0211 | 0.0196 | 1.0769 | 0.2815 | ok |
| main_clean_complete12_excl_t0walk | cac_hard_verified_clean_forward_12m | commit_ord | commit_ord | 3459 | 540 | 0.0110 | 0.0064 | 1.7277 | 0.0840 | ok |
| main_clean_complete12_excl_t0walk | cac_hard_verified_clean_forward_12m | tier_T3 | tier_T3 | 3459 | 540 | 0.0277 | 0.0153 | 1.8044 | 0.0712 | ok |
| never_announced_complete12 | cac_hard_verified_clean_forward_12m | commit_ord | commit_ord | 3108 | 348 | 0.0108 | 0.0062 | 1.7410 | 0.0817 | ok |
| never_announced_complete12 | cac_hard_verified_clean_forward_12m | tier_T3 | tier_T3 | 3108 | 348 | 0.0211 | 0.0140 | 1.5018 | 0.1331 | ok |
| no_prior_cac_complete12 | cac_hard_verified_clean_forward_12m | commit_ord | commit_ord | 3231 | 369 | 0.0085 | 0.0064 | 1.3346 | 0.1820 | ok |
| no_prior_cac_complete12 | cac_hard_verified_clean_forward_12m | tier_T3 | tier_T3 | 3231 | 369 | 0.0201 | 0.0145 | 1.3838 | 0.1664 | ok |
| zero_prior_core_complete12 | cac_hard_verified_clean_forward_12m | commit_ord | commit_ord | 1789 | 85 | 0.0176 | 0.0085 | 2.0728 | 0.0382 | ok |
| zero_prior_core_complete12 | cac_hard_verified_clean_forward_12m | tier_T3 | tier_T3 | 1789 | 85 | 0.0177 | 0.0193 | 0.9180 | 0.3586 | ok |
| main_clean_complete12_excl_t0walk | verified_minimal_any | commit_ord | commit_ord | 3459 | 1299 | 0.0455 | 0.0112 | 4.0805 | 0.0000 | ok |
| main_clean_complete12_excl_t0walk | verified_minimal_any | tier_T3 | tier_T3 | 3459 | 1299 | 0.0627 | 0.0231 | 2.7102 | 0.0067 | ok |
| never_announced_complete12 | verified_minimal_any | commit_ord | commit_ord | 3108 | 1058 | 0.0452 | 0.0123 | 3.6616 | 0.0003 | ok |
| never_announced_complete12 | verified_minimal_any | tier_T3 | tier_T3 | 3108 | 1058 | 0.0695 | 0.0249 | 2.7890 | 0.0053 | ok |
| no_prior_cac_complete12 | verified_minimal_any | commit_ord | commit_ord | 3231 | 1111 | 0.0448 | 0.0120 | 3.7333 | 0.0002 | ok |
| no_prior_cac_complete12 | verified_minimal_any | tier_T3 | tier_T3 | 3231 | 1111 | 0.0580 | 0.0243 | 2.3863 | 0.0170 | ok |
| zero_prior_core_complete12 | verified_minimal_any | commit_ord | commit_ord | 1789 | 390 | 0.0681 | 0.0163 | 4.1895 | 0.0000 | ok |
| zero_prior_core_complete12 | verified_minimal_any | tier_T3 | tier_T3 | 1789 | 390 | 0.1055 | 0.0334 | 3.1526 | 0.0016 | ok |
| main_clean_complete12_excl_t0walk | verified_minimal_any_alias | commit_ord | commit_ord | 3459 | 1302 | 0.0472 | 0.0112 | 4.2071 | 0.0000 | ok |
| main_clean_complete12_excl_t0walk | verified_minimal_any_alias | tier_T3 | tier_T3 | 3459 | 1302 | 0.0648 | 0.0234 | 2.7639 | 0.0057 | ok |
| never_announced_complete12 | verified_minimal_any_alias | commit_ord | commit_ord | 3108 | 1060 | 0.0477 | 0.0124 | 3.8505 | 0.0001 | ok |
| never_announced_complete12 | verified_minimal_any_alias | tier_T3 | tier_T3 | 3108 | 1060 | 0.0736 | 0.0251 | 2.9352 | 0.0033 | ok |
| no_prior_cac_complete12 | verified_minimal_any_alias | commit_ord | commit_ord | 3231 | 1113 | 0.0471 | 0.0120 | 3.9170 | 0.0001 | ok |
| no_prior_cac_complete12 | verified_minimal_any_alias | tier_T3 | tier_T3 | 3231 | 1113 | 0.0619 | 0.0244 | 2.5306 | 0.0114 | ok |
| zero_prior_core_complete12 | verified_minimal_any_alias | commit_ord | commit_ord | 1789 | 391 | 0.0698 | 0.0163 | 4.2828 | 0.0000 | ok |
| zero_prior_core_complete12 | verified_minimal_any_alias | tier_T3 | tier_T3 | 1789 | 391 | 0.1088 | 0.0335 | 3.2439 | 0.0012 | ok |

## 5. Firm-Unique OOF Incremental Prediction

baseline = fundamentals + prior footprint + answer length + industry/year FE；challengers add `commit_ord`, `T3`, or tier dummies. Metrics are computed after collapsing to firm-unique max score.

| sample | outcome | validation | model | n | events | delta_auc | delta_pr_auc | delta_brier_improvement | delta_precision_at_5pct | delta_top_decile_lift | baseline_pr_auc | model_pr_auc |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main_clean_complete12_excl_t0walk | cac_alias_forward_12m | firm5fold_industry_year | baseline_plus_T3 | 902 | 78 | 0.0071 | 0.0094 | 0.0005 | 0.0217 | 0.3812 | 0.4486 | 0.4580 |
| main_clean_complete12_excl_t0walk | cac_alias_forward_12m | firm5fold_industry_year | baseline_plus_commit_ord | 902 | 78 | 0.0029 | 0.0019 | 0.0001 | 0.0217 | 0.0000 | 0.4486 | 0.4506 |
| main_clean_complete12_excl_t0walk | cac_alias_forward_12m | firm5fold_industry_year | baseline_plus_tier_dummies | 902 | 78 | 0.0061 | 0.0066 | 0.0004 | 0.0217 | 0.3812 | 0.4486 | 0.4553 |
| main_clean_complete12_excl_t0walk | cac_alias_forward_12m | time2024_industry_year | baseline_plus_T3 | 459 | 66 | 0.0148 | 0.0175 | 0.0035 | 0.0000 | 0.1512 | 0.3058 | 0.3233 |
| main_clean_complete12_excl_t0walk | cac_alias_forward_12m | time2024_industry_year | baseline_plus_commit_ord | 459 | 66 | 0.0071 | 0.0061 | 0.0026 | 0.0000 | 0.1512 | 0.3058 | 0.3119 |
| main_clean_complete12_excl_t0walk | cac_alias_forward_12m | time2024_industry_year | baseline_plus_tier_dummies | 459 | 66 | 0.0159 | 0.0132 | 0.0037 | 0.0000 | 0.1512 | 0.3058 | 0.3189 |
| never_announced_complete12 | cac_alias_forward_12m | firm5fold_industry_year | baseline_plus_T3 | 889 | 72 | 0.0115 | 0.0111 | 0.0004 | 0.0000 | 0.1387 | 0.4687 | 0.4798 |
| never_announced_complete12 | cac_alias_forward_12m | firm5fold_industry_year | baseline_plus_commit_ord | 889 | 72 | 0.0088 | 0.0041 | 0.0002 | 0.0000 | 0.0000 | 0.4687 | 0.4727 |
| never_announced_complete12 | cac_alias_forward_12m | firm5fold_industry_year | baseline_plus_tier_dummies | 889 | 72 | 0.0110 | 0.0090 | 0.0003 | 0.0000 | 0.1387 | 0.4687 | 0.4776 |
| never_announced_complete12 | cac_alias_forward_12m | time2024_industry_year | baseline_plus_T3 | 416 | 55 | 0.0213 | 0.0148 | 0.0014 | 0.0000 | 0.1801 | 0.5700 | 0.5848 |
| never_announced_complete12 | cac_alias_forward_12m | time2024_industry_year | baseline_plus_commit_ord | 416 | 55 | 0.0158 | 0.0127 | 0.0013 | 0.0000 | 0.1801 | 0.5700 | 0.5827 |
| never_announced_complete12 | cac_alias_forward_12m | time2024_industry_year | baseline_plus_tier_dummies | 416 | 55 | 0.0192 | 0.0150 | 0.0016 | 0.0000 | 0.1801 | 0.5700 | 0.5850 |
| zero_prior_core_complete12 | cac_alias_forward_12m | firm5fold_industry_year | baseline_plus_T3 | 662 | 25 | 0.0379 | 0.0018 | 0.0000 | -0.0294 | 0.0000 | 0.0514 | 0.0532 |
| zero_prior_core_complete12 | cac_alias_forward_12m | firm5fold_industry_year | baseline_plus_commit_ord | 662 | 25 | 0.0580 | 0.0025 | 0.0002 | -0.0294 | 0.0000 | 0.0514 | 0.0539 |
| zero_prior_core_complete12 | cac_alias_forward_12m | firm5fold_industry_year | baseline_plus_tier_dummies | 662 | 25 | 0.0553 | 0.0016 | 0.0002 | -0.0294 | 0.0000 | 0.0514 | 0.0529 |
| zero_prior_core_complete12 | cac_alias_forward_12m | time2024_industry_year | baseline_plus_T3 | 222 | 9 | -0.0016 | 0.0020 | 0.0003 | 0.0000 | 0.0000 | 0.0735 | 0.0755 |
| zero_prior_core_complete12 | cac_alias_forward_12m | time2024_industry_year | baseline_plus_commit_ord | 222 | 9 | 0.0190 | 0.0026 | 0.0006 | 0.0000 | -1.0725 | 0.0735 | 0.0761 |
| zero_prior_core_complete12 | cac_alias_forward_12m | time2024_industry_year | baseline_plus_tier_dummies | 222 | 9 | 0.0206 | 0.0019 | 0.0006 | 0.0000 | -1.0725 | 0.0735 | 0.0754 |
| main_clean_complete12_excl_t0walk | cac_hard_verified_clean_forward_12m | firm5fold_industry_year | baseline_plus_T3 | 902 | 75 | 0.0048 | 0.0045 | 0.0004 | 0.0000 | 0.2643 | 0.4564 | 0.4609 |
| main_clean_complete12_excl_t0walk | cac_hard_verified_clean_forward_12m | firm5fold_industry_year | baseline_plus_commit_ord | 902 | 75 | 0.0018 | -0.0022 | 0.0001 | 0.0000 | 0.0000 | 0.4564 | 0.4542 |
| main_clean_complete12_excl_t0walk | cac_hard_verified_clean_forward_12m | firm5fold_industry_year | baseline_plus_tier_dummies | 902 | 75 | 0.0041 | 0.0018 | 0.0003 | 0.0000 | 0.2643 | 0.4564 | 0.4582 |
| main_clean_complete12_excl_t0walk | cac_hard_verified_clean_forward_12m | time2024_industry_year | baseline_plus_T3 | 459 | 66 | 0.0146 | 0.0129 | 0.0028 | 0.0000 | 0.1512 | 0.2992 | 0.3121 |
| main_clean_complete12_excl_t0walk | cac_hard_verified_clean_forward_12m | time2024_industry_year | baseline_plus_commit_ord | 459 | 66 | 0.0066 | 0.0065 | 0.0021 | 0.0000 | 0.1512 | 0.2992 | 0.3057 |
| main_clean_complete12_excl_t0walk | cac_hard_verified_clean_forward_12m | time2024_industry_year | baseline_plus_tier_dummies | 459 | 66 | 0.0117 | 0.0107 | 0.0029 | 0.0000 | 0.1512 | 0.2992 | 0.3099 |
| never_announced_complete12 | cac_hard_verified_clean_forward_12m | firm5fold_industry_year | baseline_plus_T3 | 889 | 69 | 0.0074 | 0.0083 | 0.0002 | 0.0000 | 0.1448 | 0.4821 | 0.4904 |
| never_announced_complete12 | cac_hard_verified_clean_forward_12m | firm5fold_industry_year | baseline_plus_commit_ord | 889 | 69 | 0.0061 | 0.0036 | 0.0001 | 0.0000 | 0.2895 | 0.4821 | 0.4856 |
| never_announced_complete12 | cac_hard_verified_clean_forward_12m | firm5fold_industry_year | baseline_plus_tier_dummies | 889 | 69 | 0.0065 | 0.0065 | 0.0001 | 0.0000 | 0.1448 | 0.4821 | 0.4886 |
| never_announced_complete12 | cac_hard_verified_clean_forward_12m | time2024_industry_year | baseline_plus_T3 | 416 | 55 | 0.0039 | 0.0097 | 0.0009 | 0.0000 | 0.1801 | 0.5661 | 0.5758 |
| never_announced_complete12 | cac_hard_verified_clean_forward_12m | time2024_industry_year | baseline_plus_commit_ord | 416 | 55 | 0.0041 | 0.0088 | 0.0009 | 0.0000 | 0.0000 | 0.5661 | 0.5749 |
| never_announced_complete12 | cac_hard_verified_clean_forward_12m | time2024_industry_year | baseline_plus_tier_dummies | 416 | 55 | 0.0070 | 0.0108 | 0.0011 | 0.0000 | 0.0000 | 0.5661 | 0.5769 |
| zero_prior_core_complete12 | cac_hard_verified_clean_forward_12m | firm5fold_industry_year | baseline_plus_T3 | 662 | 24 | 0.0270 | 0.0005 | -0.0000 | -0.0294 | 0.0000 | 0.0525 | 0.0530 |
| zero_prior_core_complete12 | cac_hard_verified_clean_forward_12m | firm5fold_industry_year | baseline_plus_commit_ord | 662 | 24 | 0.0441 | 0.0012 | 0.0001 | -0.0294 | -0.4117 | 0.0525 | 0.0537 |
| zero_prior_core_complete12 | cac_hard_verified_clean_forward_12m | firm5fold_industry_year | baseline_plus_tier_dummies | 662 | 24 | 0.0423 | 0.0005 | 0.0001 | -0.0294 | -0.8234 | 0.0525 | 0.0530 |
| zero_prior_core_complete12 | cac_hard_verified_clean_forward_12m | time2024_industry_year | baseline_plus_T3 | 222 | 9 | -0.0031 | 0.0002 | 0.0002 | 0.0000 | 1.0725 | 0.0766 | 0.0768 |
| zero_prior_core_complete12 | cac_hard_verified_clean_forward_12m | time2024_industry_year | baseline_plus_commit_ord | 222 | 9 | 0.0253 | 0.0033 | 0.0006 | 0.0000 | 1.0725 | 0.0766 | 0.0799 |
| zero_prior_core_complete12 | cac_hard_verified_clean_forward_12m | time2024_industry_year | baseline_plus_tier_dummies | 222 | 9 | 0.0232 | 0.0014 | 0.0005 | 0.0000 | 0.0000 | 0.0766 | 0.0781 |
| main_clean_complete12_excl_t0walk | verified_minimal_any | firm5fold_industry_year | baseline_plus_T3 | 902 | 260 | 0.0074 | 0.0105 | 0.0025 | -0.0217 | 0.0381 | 0.6178 | 0.6283 |
| main_clean_complete12_excl_t0walk | verified_minimal_any | firm5fold_industry_year | baseline_plus_commit_ord | 902 | 260 | 0.0139 | 0.0095 | 0.0039 | -0.0217 | 0.0762 | 0.6178 | 0.6272 |
| main_clean_complete12_excl_t0walk | verified_minimal_any | firm5fold_industry_year | baseline_plus_tier_dummies | 902 | 260 | 0.0139 | 0.0084 | 0.0038 | -0.0435 | 0.0000 | 0.6178 | 0.6262 |
| main_clean_complete12_excl_t0walk | verified_minimal_any | time2024_industry_year | baseline_plus_T3 | 459 | 175 | 0.0175 | 0.0201 | 0.0072 | 0.0435 | 0.1140 | 0.5984 | 0.6185 |
| main_clean_complete12_excl_t0walk | verified_minimal_any | time2024_industry_year | baseline_plus_commit_ord | 459 | 175 | 0.0221 | 0.0135 | 0.0086 | 0.0435 | 0.0570 | 0.5984 | 0.6119 |
| main_clean_complete12_excl_t0walk | verified_minimal_any | time2024_industry_year | baseline_plus_tier_dummies | 459 | 175 | 0.0220 | 0.0167 | 0.0083 | 0.0435 | 0.1140 | 0.5984 | 0.6151 |
| never_announced_complete12 | verified_minimal_any | firm5fold_industry_year | baseline_plus_T3 | 889 | 249 | 0.0096 | 0.0083 | 0.0025 | 0.0444 | -0.0802 | 0.6000 | 0.6083 |
| never_announced_complete12 | verified_minimal_any | firm5fold_industry_year | baseline_plus_commit_ord | 889 | 249 | 0.0149 | 0.0070 | 0.0034 | 0.0000 | -0.0401 | 0.6000 | 0.6071 |
| never_announced_complete12 | verified_minimal_any | firm5fold_industry_year | baseline_plus_tier_dummies | 889 | 249 | 0.0153 | 0.0091 | 0.0036 | 0.0222 | -0.0802 | 0.6000 | 0.6091 |
| never_announced_complete12 | verified_minimal_any | time2024_industry_year | baseline_plus_T3 | 416 | 150 | 0.0139 | 0.0068 | 0.0047 | 0.0000 | 0.0000 | 0.6200 | 0.6268 |
| never_announced_complete12 | verified_minimal_any | time2024_industry_year | baseline_plus_commit_ord | 416 | 150 | 0.0164 | 0.0022 | 0.0048 | 0.0000 | 0.0660 | 0.6200 | 0.6222 |
| never_announced_complete12 | verified_minimal_any | time2024_industry_year | baseline_plus_tier_dummies | 416 | 150 | 0.0143 | 0.0016 | 0.0038 | 0.0000 | 0.0660 | 0.6200 | 0.6216 |
| zero_prior_core_complete12 | verified_minimal_any | firm5fold_industry_year | baseline_plus_T3 | 662 | 123 | 0.0197 | 0.0150 | 0.0021 | 0.1176 | 0.5623 | 0.3165 | 0.3315 |
| zero_prior_core_complete12 | verified_minimal_any | firm5fold_industry_year | baseline_plus_commit_ord | 662 | 123 | 0.0340 | 0.0115 | 0.0031 | 0.0294 | 0.1607 | 0.3165 | 0.3281 |
| zero_prior_core_complete12 | verified_minimal_any | firm5fold_industry_year | baseline_plus_tier_dummies | 662 | 123 | 0.0334 | 0.0143 | 0.0030 | 0.0294 | 0.2410 | 0.3165 | 0.3308 |
| zero_prior_core_complete12 | verified_minimal_any | time2024_industry_year | baseline_plus_T3 | 222 | 42 | 0.0410 | 0.0436 | 0.0060 | 0.1667 | 0.2298 | 0.2729 | 0.3166 |
| zero_prior_core_complete12 | verified_minimal_any | time2024_industry_year | baseline_plus_commit_ord | 222 | 42 | 0.0507 | 0.0386 | 0.0060 | 0.0833 | 0.2298 | 0.2729 | 0.3116 |
| zero_prior_core_complete12 | verified_minimal_any | time2024_industry_year | baseline_plus_tier_dummies | 222 | 42 | 0.0517 | 0.0491 | 0.0061 | 0.1667 | 0.4596 | 0.2729 | 0.3220 |
| main_clean_complete12_excl_t0walk | verified_minimal_any_alias | firm5fold_industry_year | baseline_plus_T3 | 902 | 262 | 0.0081 | 0.0103 | 0.0027 | -0.0217 | -0.0378 | 0.6206 | 0.6310 |
| main_clean_complete12_excl_t0walk | verified_minimal_any_alias | firm5fold_industry_year | baseline_plus_commit_ord | 902 | 262 | 0.0151 | 0.0102 | 0.0042 | -0.0217 | 0.0378 | 0.6206 | 0.6308 |
| main_clean_complete12_excl_t0walk | verified_minimal_any_alias | firm5fold_industry_year | baseline_plus_tier_dummies | 902 | 262 | 0.0156 | 0.0093 | 0.0041 | -0.0435 | -0.0378 | 0.6206 | 0.6299 |
| main_clean_complete12_excl_t0walk | verified_minimal_any_alias | time2024_industry_year | baseline_plus_T3 | 459 | 175 | 0.0187 | 0.0216 | 0.0076 | 0.0435 | 0.1140 | 0.5988 | 0.6204 |
| main_clean_complete12_excl_t0walk | verified_minimal_any_alias | time2024_industry_year | baseline_plus_commit_ord | 459 | 175 | 0.0232 | 0.0137 | 0.0090 | 0.0435 | 0.0570 | 0.5988 | 0.6125 |
| main_clean_complete12_excl_t0walk | verified_minimal_any_alias | time2024_industry_year | baseline_plus_tier_dummies | 459 | 175 | 0.0232 | 0.0168 | 0.0089 | 0.0435 | 0.1140 | 0.5988 | 0.6156 |
| never_announced_complete12 | verified_minimal_any_alias | firm5fold_industry_year | baseline_plus_T3 | 889 | 251 | 0.0108 | 0.0091 | 0.0027 | 0.0444 | -0.1194 | 0.6014 | 0.6105 |
| never_announced_complete12 | verified_minimal_any_alias | firm5fold_industry_year | baseline_plus_commit_ord | 889 | 251 | 0.0161 | 0.0072 | 0.0036 | 0.0000 | -0.1194 | 0.6014 | 0.6086 |
| never_announced_complete12 | verified_minimal_any_alias | firm5fold_industry_year | baseline_plus_tier_dummies | 889 | 251 | 0.0166 | 0.0093 | 0.0039 | 0.0222 | -0.1194 | 0.6014 | 0.6107 |
| never_announced_complete12 | verified_minimal_any_alias | time2024_industry_year | baseline_plus_T3 | 416 | 150 | 0.0156 | 0.0080 | 0.0050 | 0.0000 | 0.0000 | 0.6202 | 0.6282 |
| never_announced_complete12 | verified_minimal_any_alias | time2024_industry_year | baseline_plus_commit_ord | 416 | 150 | 0.0185 | 0.0034 | 0.0052 | 0.0000 | 0.0660 | 0.6202 | 0.6236 |
| never_announced_complete12 | verified_minimal_any_alias | time2024_industry_year | baseline_plus_tier_dummies | 416 | 150 | 0.0166 | 0.0025 | 0.0043 | 0.0000 | 0.0660 | 0.6202 | 0.6227 |
| zero_prior_core_complete12 | verified_minimal_any_alias | firm5fold_industry_year | baseline_plus_T3 | 662 | 124 | 0.0230 | 0.0164 | 0.0026 | 0.1176 | 0.4781 | 0.3154 | 0.3318 |
| zero_prior_core_complete12 | verified_minimal_any_alias | firm5fold_industry_year | baseline_plus_commit_ord | 662 | 124 | 0.0373 | 0.0126 | 0.0035 | 0.0294 | 0.1594 | 0.3154 | 0.3280 |
| zero_prior_core_complete12 | verified_minimal_any_alias | firm5fold_industry_year | baseline_plus_tier_dummies | 662 | 124 | 0.0376 | 0.0155 | 0.0035 | 0.0588 | 0.2390 | 0.3154 | 0.3310 |
| zero_prior_core_complete12 | verified_minimal_any_alias | time2024_industry_year | baseline_plus_T3 | 222 | 42 | 0.0437 | 0.0460 | 0.0060 | 0.1667 | 0.2298 | 0.2717 | 0.3177 |
| zero_prior_core_complete12 | verified_minimal_any_alias | time2024_industry_year | baseline_plus_commit_ord | 222 | 42 | 0.0509 | 0.0394 | 0.0058 | 0.0833 | 0.2298 | 0.2717 | 0.3111 |
| zero_prior_core_complete12 | verified_minimal_any_alias | time2024_industry_year | baseline_plus_tier_dummies | 222 | 42 | 0.0537 | 0.0500 | 0.0060 | 0.1667 | 0.4596 | 0.2717 | 0.3217 |

## 6. Outputs

- `results/v88_cac_hardclean_merge_20260621/qa_v88_hardclean_truth_panel_20260621.csv`
- `results/v88_cac_hardclean_merge_20260621/qa_v88_model_panel_full_20260621.csv.gz`
- `results/v88_cac_hardclean_merge_20260621/v88_type_proxy_old_new_20260621.csv`
- `results/v88_cac_hardclean_merge_20260621/v88_oof_metrics_old_new_20260621.csv`
- `results/v88_cac_hardclean_merge_20260621/v88_oof_delta_old_new_20260621.csv`
- `results/v88_cac_hardclean_merge_20260621/v88_gate_decision_20260621.csv`

## 7. Next Gate

- Do not build v88b tuning. The next required gate is manual D* PPV on 60-100 rows.
- If D* PPV passes, this line can continue as company-side measurement/prediction. If not, shelve or demote to descriptive measurement asset.
