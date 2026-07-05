# T15 v2 staggered DDD and event-study diagnostics

- Input: `/Users/mac/computerscience/23实证选题探索/T15/data_fill/T15_v2_分组口径_软件业新设_取数表_2024-01至2026-05.csv`
- Output directory: `/Users/mac/computerscience/23实证选题探索/T15/results/t15_v2_ddd_event_20260627`
- Industry long table: software = `sw_opc_new`; non-exposed placebo = wholesale `placebo_nonai_opc_new`.
- DDD model: `asinh(opc) ~ treated_post × software + district_month FE + industry_month FE + district_industry FE`, clustered by district.
- Because there is no wholesale all-firm denominator, the `opc_share` check is a software-only DID, not a valid DDD.

## Treatment timing: filled Shenzhen districts

| district | assigned_status | post_start_month | evidence | confidence |
| --- | --- | --- | --- | --- |
| 南山区 | treated | 2025-03 | 2024-06只是人工智能场景应用“揭榜挂帅”项目建议征集和25个征集方向；正式2025年人工智能场景应用示范“揭榜挂帅”项目榜单首批于2025-03-26发布，10项榜单需求。 | medium_high |
| 宝安区 | control | NA | 2025-11-30前海-宝安“宝景创享”发布机会/能力清单，超500项，但为混合场景且非纯AI区级清单；主回归按control。 | medium |
| 福田区 | control | NA | 2025-02-26发布的是梅林街道首批24个“AI+城市治理”场景，属于街道/平台试点，不是全区正式AI清单；主回归按control，敏感性需留意2025后污染。 | medium |
| 罗湖区 | control | NA | 2024年计划执行报告提及发布49类“AI+”大模型应用场景，但目前缺首次正式发布页、完整清单和精确月份；主回归暂按control，另跑no_luohu敏感性。 | low |
| 龙华区 | treated | 2026-01 | 龙华区2026年第一批应用场景项目清单于2026-01-29发布，需求清单90项、能力清单60项；但口径是混合应用场景，不是纯AI，且样本只剩2026-01至2026-05短post。 | medium_low |
| 龙岗区 | treated | 2024-07 | 区政府2024-07-03落款行动方案附件发布首批龙岗区“城市+AI”应用场景推进清单，40个场景；网页发布时间2024-07-11，月度处理按落款/清单月2024-07。 | high |

## Main DDD coefficients

| spec | coef | cluster_se | cluster_p | permutation_p | approx_pct_effect | n_obs | n_clusters |
| --- | --- | --- | --- | --- | --- | --- | --- |
| primary_all6_staggered | 0.030 | 0.155 | 0.856 | 0.833 | 3.025 | 348 | 6 |
| no_luohu_ambiguous_control | 0.107 | 0.103 | 0.357 | 0.317 | 11.340 | 290 | 5 |
| early_strict_longgang_2024 | 0.017 | 0.194 | 0.936 | 1.000 | 1.713 | 96 | 4 |
| early_strict_longgang_2024_no_luohu | 0.008 | 0.414 | 0.987 | 1.000 | 0.764 | 72 | 3 |

## Software OPC share check

| spec | coef | cluster_se | cluster_p | permutation_p | share_pp_effect | n_obs | n_clusters |
| --- | --- | --- | --- | --- | --- | --- | --- |
| primary_all6_staggered | -0.060 | 0.022 | 0.040 | 0.117 | -5.952 | 174 | 6 |
| no_luohu_ambiguous_control | -0.049 | 0.020 | 0.070 | 0.200 | -4.881 | 145 | 5 |
| early_strict_longgang_2024 | -0.116 | 0.029 | 0.029 | 0.250 | -11.566 | 48 | 4 |
| early_strict_longgang_2024_no_luohu | -0.091 | 0.012 | 0.017 | 0.333 | -9.093 | 36 | 3 |

## Event-study pulse check

- Primary DDD triple coef = 0.030, cluster p = 0.856, permutation p = 0.833, approx pct = 3.0%.
- Primary share DID coef = -0.060, cluster p = 0.040, permutation p = 0.117, share effect = -6.0 pp.
- DDD pre-trend window rel -6..-2: max |coef| = 0.058, min cluster p = 0.752; post window rel 0..6: max |coef| = 0.186.
- Share pre-trend window rel -6..-2: max |coef| = 0.045, min cluster p = 0.235.

Interpretation without polish: if the coefficient is not stable across the no-Luohu/early-strict checks, or the permutation p is large, do not call it an AI policy effect. With six districts, the cluster p-values are only descriptive; the permutation p is the safer small-sample diagnostic.

## 2024-07 common-shock check

The table below shows local software OPC-share changes around the 2024-07 company-law month. A broad simultaneous jump means simple post dummies are contaminated; district-month FE in the DDD is doing necessary work.

| district_en | 2024-05 | 2024-06 | 2024-07 | 2024-08 | delta_2024_07_vs_06_pp | delta_2024_08_vs_06_pp |
| --- | --- | --- | --- | --- | --- | --- |
| Nanshan | 0.439 | 0.421 | 0.570 | 0.532 | 14.905 | 11.146 |
| Baoan | 0.418 | 0.368 | 0.544 | 0.482 | 17.573 | 11.450 |
| Futian | 0.264 | 0.275 | 0.534 | 0.536 | 25.915 | 26.168 |
| Luohu | 0.379 | 0.610 | 0.694 | 0.623 | 8.469 | 1.319 |
| Longhua | 0.535 | 0.508 | 0.660 | 0.604 | 15.218 | 9.535 |
| Longgang | 0.458 | 0.460 | 0.589 | 0.635 | 12.867 | 17.430 |

## Output files

- `treatment_timing_table.csv`
- `treatment_timing_filled_shenzhen.csv`
- `ddd_results.csv`
- `share_did_results.csv`
- `ddd_event_study_asinh_opc.csv`
- `share_event_study_opc_share.csv`
- `permutation_distributions.csv`
- `company_law_2024_07_share_check.csv`
- `filled_shenzhen_summary.csv`
- `data_quality_flags.csv`
- `ddd_event_study_asinh_opc.png`
- `share_event_study_opc_share.png`
- `opc_share_timeseries_by_district.png`
- `opc_share_timeseries_facets.png`
