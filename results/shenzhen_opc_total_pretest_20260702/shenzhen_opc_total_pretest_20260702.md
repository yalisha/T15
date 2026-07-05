# 深圳一人公司总量预实验（天眼查记录）

- raw data: `/Users/mac/computerscience/23实证选题探索/T15/data_fill/data_orgin/tianyancha_count_records_2026-07-02_shenzhen_llc_opc_raw.tsv`
- clean data: `/Users/mac/computerscience/23实证选题探索/T15/data_fill/data_orgin/tianyancha_shenzhen_opc_llc_monthly_2022-01_2026-05.csv`
- figure: `/Users/mac/computerscience/23实证选题探索/T15/results/shenzhen_opc_total_pretest_20260702/shenzhen_opc_total_pretest_20260702.png`
- 口径：`opc_org_label_new` 使用天眼查组织机构筛选 `一人有限责任公司`；`llc_org_label_new` 使用 `有限责任公司`。
- 注意：仍不是最终 `有限责任公司 + 股东人数=1` 口径。

- `opc_share_in_llc_label`: post_202407 coef = 0.2279, robust se = 0.0150, p = 4.207e-52, n = 53
- `log_opc_nonopc_llc`: post_202407 coef = 0.9358, robust se = 0.0656, p = 4.036e-46, n = 53
- `asinh_opc`: post_202407 coef = 0.4930, robust se = 0.0887, p = 2.697e-08, n = 53
- `asinh_llc`: post_202407 coef = 0.0620, robust se = 0.0824, p = 0.4518, n = 53

## 时段均值
- 2022: LLC月均=20821, OPC月均=8894, OPC/LLC=0.428
- 2023: LLC月均=24813, OPC月均=10810, OPC/LLC=0.436
- 2024H1: LLC月均=23579, OPC月均=10099, OPC/LLC=0.428
- 2024H2: LLC月均=28914, OPC月均=19054, OPC/LLC=0.655
- 2025: LLC月均=28803, OPC月均=19106, OPC/LLC=0.662
- 2026JanMay: LLC月均=30120, OPC月均=21149, OPC/LLC=0.697
