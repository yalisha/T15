# 全国一人公司总量预实验（天眼查记录）

- clean data: `/Users/mac/computerscience/23实证选题探索/T15/data_fill/data_orgin/tianyancha_national_opc_llc_monthly_2022-01_2026-05.csv`
- figure: `/Users/mac/computerscience/23实证选题探索/T15/results/national_opc_total_pretest_20260702/national_opc_total_pretest_20260702.png`
- 口径：`opc_org_label_new` 使用天眼查组织机构筛选 `一人有限责任公司`；`llc_org_label_new` 使用 `有限责任公司`。
- 注意：这仍不是最终 `股东人数=1` OPC 口径，主要用于检查全国总量是否存在断点。

- `opc_share_in_llc_label`: post_202407 coef = 0.1763, robust se = 0.0165, p = 1.431e-26, n = 52
- `log_opc_nonopc_llc`: post_202407 coef = 0.7261, robust se = 0.0736, p = 5.958e-23, n = 52
- `asinh_opc`: post_202407 coef = 0.2724, robust se = 0.0862, p = 0.001585, n = 53
- `asinh_llc`: post_202407 coef = -0.0419, robust se = 0.0746, p = 0.5741, n = 52

## 时段均值
- 2022: LLC月均=622762, OPC月均=313377, OPC/LLC=0.501, OPC/九类=0.435
- 2023: LLC月均=729649, OPC月均=356899, OPC/LLC=0.489, OPC/九类=0.419
- 2024H1: LLC月均=630606, OPC月均=303804, OPC/LLC=0.482, OPC/九类=0.413
- 2024H2: LLC月均=651947, OPC月均=417504, OPC/LLC=0.640, OPC/九类=0.548
- 2025: LLC月均=702026, OPC月均=489942, OPC/LLC=0.697, OPC/九类=0.616
- 2026-01至05: LLC月均=664143, OPC月均=481437, OPC/LLC=0.722, OPC/九类=0.650
