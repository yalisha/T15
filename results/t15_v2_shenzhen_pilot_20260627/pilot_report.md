# T15 v2 Shenzhen pilot run

- Input: `/Users/mac/computerscience/23实证选题探索/T15/data_fill/T15_v2_分组口径_软件业新设_取数表_2024-01至2026-05.csv`
- Output directory: `/Users/mac/computerscience/23实证选题探索/T15/results/t15_v2_shenzhen_pilot_20260627`
- Filled complete rows: 174
- Filled complete units: 6
- Main clean pilot: Longgang vs Futian/Baoan/Luohu, 2024-01 to 2024-12.
- Event month: 2024-07, based on Longgang's first strict clean city+AI scene list.

## Data coverage

| city | district | complete months |
|---|---:|---:|
| 深圳 | 南山区 | 29 |
| 深圳 | 宝安区 | 29 |
| 深圳 | 福田区 | 29 |
| 深圳 | 罗湖区 | 29 |
| 深圳 | 龙华区 | 29 |
| 深圳 | 龙岗区 | 29 |

## Data quality flags

- Flagged rows: 1.
- 深圳 / 龙华区 / 25-Nov: sw_all=417, sw_opc=585, placebo=663.

## Main 2024 DID diagnostics

| outcome | simple DID | FE coef | HC1 se | p | scale note |
|---|---:|---:|---:|---:|---|
| opc_share | -0.116 | -0.116 | 0.043 | 0.008 | share coef = -11.6 pp |
| asinh_sw_opc_new | -0.253 | -0.253 | 0.153 | 0.098 | approx pct = -22.3% |
| asinh_sw_all_new | 0.000 | 0.000 | 0.125 | 0.998 | approx pct = 0.0% |
| asinh_placebo_nonai_opc_new | -0.270 | -0.270 | 0.152 | 0.075 | approx pct = -23.7% |

## 2024 control-set sensitivity

| spec | outcome | FE coef | HC1 se | p | scale note |
|---|---|---:|---:|---:|---|
| lg_2024_clean_controls | opc_share | -0.116 | 0.043 | 0.008 | share coef = -11.6 pp |
| lg_2024_clean_controls | asinh_sw_opc_new | -0.253 | 0.153 | 0.098 | approx pct = -22.3% |
| lg_2024_clean_controls | asinh_placebo_nonai_opc_new | -0.270 | 0.152 | 0.075 | approx pct = -23.7% |
| lg_2024_clean_no_luohu | opc_share | -0.091 | 0.040 | 0.024 | share coef = -9.1 pp |
| lg_2024_clean_no_luohu | asinh_sw_opc_new | -0.096 | 0.138 | 0.486 | approx pct = -9.2% |
| lg_2024_clean_no_luohu | asinh_placebo_nonai_opc_new | -0.104 | 0.084 | 0.214 | approx pct = -9.9% |
| lg_2024_vs_futian | opc_share | -0.080 | 0.047 | 0.091 | share coef = -8.0 pp |
| lg_2024_vs_futian | asinh_sw_opc_new | -0.293 | 0.120 | 0.014 | approx pct = -25.4% |
| lg_2024_vs_futian | asinh_placebo_nonai_opc_new | -0.150 | 0.041 | 0.000 | approx pct = -14.0% |
| lg_2024_vs_baoan | opc_share | -0.102 | 0.048 | 0.033 | share coef = -10.2 pp |
| lg_2024_vs_baoan | asinh_sw_opc_new | 0.100 | 0.178 | 0.574 | approx pct = 10.5% |
| lg_2024_vs_baoan | asinh_placebo_nonai_opc_new | -0.058 | 0.132 | 0.663 | approx pct = -5.6% |
| lg_2024_vs_luohu | opc_share | -0.165 | 0.069 | 0.016 | share coef = -16.5 pp |
| lg_2024_vs_luohu | asinh_sw_opc_new | -0.566 | 0.253 | 0.026 | approx pct = -43.2% |
| lg_2024_vs_luohu | asinh_placebo_nonai_opc_new | -0.602 | 0.290 | 0.038 | approx pct = -45.2% |
| lg_2024_all_filled_others | opc_share | -0.080 | 0.036 | 0.027 | share coef = -8.0 pp |
| lg_2024_all_filled_others | asinh_sw_opc_new | -0.190 | 0.121 | 0.115 | approx pct = -17.3% |
| lg_2024_all_filled_others | asinh_placebo_nonai_opc_new | -0.215 | 0.126 | 0.087 | approx pct = -19.4% |

## Full-window sensitivity

This keeps the same clean controls but extends the window to 2026-05. It is diagnostic only because 2025+ contains national AI shocks and later local policies.

| outcome | FE coef | HC1 se | p | scale note |
|---|---:|---:|---:|---|
| opc_share | -0.123 | 0.032 | 0.000 | share coef = -12.3 pp |
| asinh_sw_opc_new | -0.150 | 0.103 | 0.145 | approx pct = -13.9% |
| asinh_sw_all_new | 0.115 | 0.097 | 0.238 | approx pct = 12.1% |
| asinh_placebo_nonai_opc_new | -0.137 | 0.065 | 0.034 | approx pct = -12.8% |

## Files

- `did_results.csv`: DID and sensitivity estimates.
- `event_study_2024_clean_controls.csv`: relative-month gap coefficients, omitting 2024-06.
- `filled_unit_summary.csv`: coverage and count summaries by unit.
- `data_quality_flags.csv`: mechanical flags such as opc > all.
- `trend_opc_share_2024_clean_controls.png`, `trend_sw_opc_count_2024_clean_controls.png`, `trend_wholesale_placebo_opc_2024_clean_controls.png`: quick trend plots.

