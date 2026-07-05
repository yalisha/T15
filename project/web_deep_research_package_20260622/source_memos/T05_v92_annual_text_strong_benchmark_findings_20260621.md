# v92 findings：年报-CAC 强 benchmark 再试

生成时间：2026-06-21
Gate：`AMBER_TINY_INCREMENT_AFTER_BENCHMARK`

## 1. 这版比 v91 多做了什么

v91 证明年报非泄漏文本可以打过 `行业 + 年份 + 文本长度` 的弱基线。但这个基线不够硬，因为 CAC 事件高度集中在软件、互联网、资本市场服务等行业。

v92 改成更硬的 horse-race：

- 基线加入 `industry_d × report_year`，尽量只看行业年份桶内的排序能力。
- 加入简单财务控制：收入规模、收入增长、毛利率。
- 加入年报披露日前正式 GenAI 公告 prior：A 类公告数量、12m A 类公告、model/app/own 等。
- 加入年报披露日前互动问答 prior：是否有 GenAI QA、max/mean commit_ord、T3、specific 等。
- 再看年报文本是否还能在上述 prior channels 之后增加 OOF AP/top10 precision。

## 2. 样本支持

| outcome | n | firms | events | base_rate | prior_A_any_share | prior_QA_any_share |
| --- | --- | --- | --- | --- | --- | --- |
| future_any_cac_hard_12m | 20730 | 5562 | 178 | 0.0086 | 0.0070 | 0.1487 |
| future_genai_service_cac_24m | 15216 | 5444 | 127 | 0.0083 | 0.0041 | 0.1004 |

## 3. OOF 结果

| outcome | model | n | events | base_rate | ap | delta_ap_vs_base_industry_period_fin | delta_ap_vs_prior_channels_over_strong_base | roc_auc | top10_precision | delta_top10_vs_base_industry_period_fin | delta_top10_vs_prior_channels_over_strong_base | top10_lift |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| future_any_cac_hard_12m | annual_text_over_strong_base | 20730 | 178 | 0.0086 | 0.1321 | 0.0097 | 0.0079 | 0.8931 | 0.0632 | 0.0000 | -0.0024 | 7.3596 |
| future_any_cac_hard_12m | base_industry_year_fin | 20730 | 178 | 0.0086 | 0.1318 | 0.0094 | 0.0076 | 0.9051 | 0.0646 | 0.0014 | -0.0010 | 7.5281 |
| future_any_cac_hard_12m | annual_text_plus_prior_channels | 20730 | 178 | 0.0086 | 0.1272 | 0.0047 | 0.0030 | 0.9113 | 0.0671 | 0.0039 | 0.0014 | 7.8090 |
| future_any_cac_hard_12m | prior_channels_over_strong_base | 20730 | 178 | 0.0086 | 0.1242 | 0.0018 | 0.0000 | 0.9030 | 0.0656 | 0.0024 | 0.0000 | 7.6404 |
| future_any_cac_hard_12m | base_industry_period_fin | 20730 | 178 | 0.0086 | 0.1224 | 0.0000 | -0.0018 | 0.8784 | 0.0632 | 0.0000 | -0.0024 | 7.3596 |
| future_genai_service_cac_24m | prior_channels_over_strong_base | 15216 | 127 | 0.0083 | 0.2104 | 0.0485 | 0.0000 | 0.9442 | 0.0703 | 0.0046 | 0.0000 | 8.4230 |
| future_genai_service_cac_24m | annual_text_plus_prior_channels | 15216 | 127 | 0.0083 | 0.2066 | 0.0448 | -0.0038 | 0.9424 | 0.0710 | 0.0053 | 0.0007 | 8.5017 |
| future_genai_service_cac_24m | annual_text_over_strong_base | 15216 | 127 | 0.0083 | 0.1628 | 0.0010 | -0.0476 | 0.9317 | 0.0670 | 0.0013 | -0.0033 | 8.0294 |
| future_genai_service_cac_24m | base_industry_period_fin | 15216 | 127 | 0.0083 | 0.1619 | 0.0000 | -0.0485 | 0.9233 | 0.0657 | 0.0000 | -0.0046 | 7.8719 |
| future_genai_service_cac_24m | base_industry_year_fin | 15216 | 127 | 0.0083 | 0.1479 | -0.0139 | -0.0625 | 0.9309 | 0.0677 | 0.0020 | -0.0026 | 8.1081 |

## 4. top30 命中

- `future_any_cac_hard_12m` top30: 3/30 = `0.1000`.
- `future_genai_service_cac_24m` top30: 13/30 = `0.4333`.

## 5. blind-zone 切片

进一步剔除年报披露日前已有 A 类正式公告、已有 GenAI QA 的 firm-years：

| outcome | model | n | events | base_rate | ap | delta_ap_vs_base | top10_precision | delta_top10_vs_base |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| future_any_cac_hard_12m | base_industry_period_fin | 17609 | 48 | 0.0027 | 0.0794 | 0.0000 | 0.0170 | 0.0000 |
| future_any_cac_hard_12m | annual_text_over_strong_base | 17609 | 48 | 0.0027 | 0.0957 | 0.0163 | 0.0176 | 0.0006 |
| future_any_cac_hard_12m | annual_text_plus_prior_channels | 17609 | 48 | 0.0027 | 0.1009 | 0.0216 | 0.0182 | 0.0011 |
| future_genai_service_cac_24m | base_industry_period_fin | 13672 | 47 | 0.0034 | 0.1308 | 0.0000 | 0.0270 | 0.0000 |
| future_genai_service_cac_24m | annual_text_over_strong_base | 13672 | 47 | 0.0034 | 0.1347 | 0.0039 | 0.0278 | 0.0007 |
| future_genai_service_cac_24m | annual_text_plus_prior_channels | 13672 | 47 | 0.0034 | 0.1301 | -0.0007 | 0.0285 | 0.0015 |

这个切片支持一个更窄的说法：在没有近距离公告/互动问答 prior 的 blind zone 里，年报文本对 `any CAC 12m` 有一点增量；但事件数只有 48，`genai_service 24m` 基本没有稳健增量。

## 6. 当前判断

- 这版的关键列是 `delta_ap_vs_prior_channels_over_strong_base`：如果 `annual_text_plus_prior_channels` 仍为正，说明年报文本在公告/互动问答 prior 之后还有增量。
- 如果正但小于 0.01，只能说有弱增量，不足以当强预测贡献。
- 如果变负，说明 v91 的信号基本被行业年份和 prior channels 吃掉。
- 即便为正，也仍是 predictive/descriptive，不写因果。

## 7. 输入来源

| source | path | rows |
| --- | --- | --- |
| v91 annual firm-report-year panel | results/v91_non_event_text_cac_prediction_20260621/firm_report_year_panel.csv.gz | 26312 |
| formal GenAI announcements | results/v56_v55_expanded_llm_empirical_tables_20260612/expanded_event_samples.csv | 2114 |
| QA v11 consolidated panel | results/v11_consolidated_dataset_20260615/qa_v11_consolidated_analysis_panel_20260615.csv.gz | 8000 |
| annual financial controls | results/v13_peer_validity_gate_20260531/financials_fs_comins_annual_metrics.csv.gz | 26790 |

## 8. 输出文件

- `results/v92_annual_report_cac_strong_benchmark_20260621/panel_with_benchmarks.csv.gz`
- `results/v92_annual_report_cac_strong_benchmark_20260621/sample_support.csv`
- `results/v92_annual_report_cac_strong_benchmark_20260621/oof_prediction_metrics.csv`
- `results/v92_annual_report_cac_strong_benchmark_20260621/oof_prediction_metrics_with_delta.csv`
- `results/v92_annual_report_cac_strong_benchmark_20260621/oof_fold_metrics.csv`
- `results/v92_annual_report_cac_strong_benchmark_20260621/oof_predictions.csv`
- `results/v92_annual_report_cac_strong_benchmark_20260621/top30_hit_summary.csv`
- `results/v92_annual_report_cac_strong_benchmark_20260621/blindzone_no_prior_channel_metrics.csv`
