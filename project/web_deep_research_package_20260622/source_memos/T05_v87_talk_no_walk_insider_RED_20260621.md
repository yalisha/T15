# v87 公告级 talk-no-walk × 内部人减持 pilot findings

- Gate：`RED_LOW_POWER_MAIN_CELL`
- 判定理由：Main no-walk post-12m TMT secondary-market selling events=12, below the handoff <20 red threshold.
- 研究口径：A_all 可信 GenAI 公告，`announcement_date <= 2024-12-31`，组内对照 `talk_no_walk_ann` vs `talk_walk_ann`。
- CAC walk/no-walk：使用 v69 registry traceback 的 `listed_code`；日期主用 `filing_date`，缺失时用 `batch_public_date` 回退。
- 减持主口径：CSMAR RM_SHReducingShares，`ChangeType==10` 二级市场，`IsTMT` 含 1；金额只汇总 `Unit=='CNY'`。
- 强度口径：`Amount` 为元，`MarketValue` 按 CSMAR 常见千元量级折算为元后相除。
- 安慰剂前窗：`announcement_date - 6m` 到公告日前一天，避免和后窗重叠。

## 1. Cell gate

| cell | events | firms | post12_tmt_sell_events | note |
|---|---|---|---|---|
| A_all_credible_all_dates | 203 | 160 |  | Before 12m-window cutoff. |
| A_all_credible_complete12_cutoff | 118 | 92 | 14 | announcement_date <= 2024-12-31. |
| talk_no_walk_ann | 101 | 80 | 12 | No CAC landing within 12m. |
| talk_walk_ann | 17 | 12 | 2 | CAC landing within 12m. |
| talk_no_walk_ann_broad_tmt_or_firstholder | 101 | 80 | 16 | Backup loosens holder scope to TMT OR first holder. |

## 2. Group comparison

| walk_status | events | firms | cac_forward_12m_events | pre_6m_tmt_mkt_any_events | pre_6m_tmt_mkt_any_rate | pre_6m_tmt_mkt_amt_to_mktcap_mean | pre_6m_tmt_mkt_ratio_sum_mean | post_6m_tmt_mkt_any_events | post_6m_tmt_mkt_any_rate | post_6m_tmt_mkt_amt_to_mktcap_mean | post_6m_tmt_mkt_ratio_sum_mean | post_12m_tmt_mkt_any_events | post_12m_tmt_mkt_any_rate | post_12m_tmt_mkt_amt_to_mktcap_mean | post_12m_tmt_mkt_ratio_sum_mean | post_12m_tmt_or_first_mkt_any_events | post_12m_tmt_or_first_mkt_any_rate | post_12m_tmt_or_first_mkt_amt_to_mktcap_mean | post_12m_tmt_or_first_mkt_ratio_sum_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| talk_no_walk_ann | 101 | 80 | 0 | 9 | 0.0891 | 0.0076 | 0.0860 | 6 | 0.0594 | 0.0047 | 0.0271 | 12 | 0.1188 | 0.0044 | 0.0508 | 16 | 0.1584 | 0.0051 | 0.0805 |
| talk_walk_ann | 17 | 12 | 17 | 1 | 0.0588 |  | 0.0618 | 1 | 0.0588 | 0.0008 | 0.0041 | 2 | 0.1176 | 0.0005 | 0.0051 | 5 | 0.2941 | 0.0054 | 0.1634 |

## 3. Pairwise tests

| metric | test | no_walk_n | walk_n | no_walk_count_or_nonmissing | walk_count_or_nonmissing | no_walk_mean | walk_mean | diff_no_walk_minus_walk | se | p_value |
|---|---|---|---|---|---|---|---|---|---|---|
| pre_6m_tmt_mkt_any | Fisher exact | 101 | 17 | 9 | 1 | 0.0891 | 0.0588 | 0.0303 |  | 1.0000 |
| post_6m_tmt_mkt_any | Fisher exact | 101 | 17 | 6 | 1 | 0.0594 | 0.0588 | 0.0006 |  | 1.0000 |
| post_12m_tmt_mkt_any | Fisher exact | 101 | 17 | 12 | 2 | 0.1188 | 0.1176 | 0.0012 |  | 1.0000 |
| post_12m_tmt_or_first_mkt_any | Fisher exact | 101 | 17 | 16 | 5 | 0.1584 | 0.2941 | -0.1357 |  | 0.1824 |

## 4. LPM checks

| sample | spec | outcome | term | n | firms | clusters | k | rank | y_mean | coef | se | t | p_value | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_all_credible_complete12 | raw_no_fe | pre_6m_tmt_mkt_any | talk_no_walk_ann | 118 | 92 | 92 | 2 | 2 | 0.0847 | 0.0303 | 0.0679 | 0.4458 | 0.6557 | ok |
| A_all_credible_complete12 | industry_month_fe | pre_6m_tmt_mkt_any | talk_no_walk_ann | 118 | 92 | 92 | 28 | 28 | 0.0847 | 0.0238 | 0.0620 | 0.3840 | 0.7010 | ok |
| A_all_credible_complete12 | raw_no_fe | post_12m_tmt_mkt_any | talk_no_walk_ann | 118 | 92 | 92 | 2 | 2 | 0.1186 | 0.0012 | 0.0931 | 0.0125 | 0.9900 | ok |
| A_all_credible_complete12 | industry_month_fe | post_12m_tmt_mkt_any | talk_no_walk_ann | 118 | 92 | 92 | 28 | 28 | 0.1186 | 0.0245 | 0.1312 | 0.1870 | 0.8517 | ok |

## 5. Required caveats

- 这是 pilot，不是正式 battery；样本只有 A_all 可信公告，12m 可观测后窗后更小。
- v69 中深度合成/算法备案没有 `filing_date`，本轮用 `batch_public_date` 作回退；2026-06-17 CAC refresh 尚未 hard-clean merge 到公告事件。
- RM_SHReducingShares 存在分号拼接多股东行；本轮不拆分金额，只把该行作为一次 qualifying row，避免金额乘倍。
- LPM 是描述性相关，不支持因果语言；年月 FE 只吸收公告月共同冲击，不构成外生识别。
- 本轮不做质押异质性，除非主检验至少过灰/绿信号。

## 6. Files

- Event panel: `results/v87_announcement_talk_no_walk_insider_pilot_20260621/v87_announcement_talk_no_walk_insider_panel_20260621.csv`
- Cell counts: `results/v87_announcement_talk_no_walk_insider_pilot_20260621/v87_cell_gate_counts_20260621.csv`
- Pairwise tests: `results/v87_announcement_talk_no_walk_insider_pilot_20260621/v87_pairwise_tests_20260621.csv`
- LPM regressions: `results/v87_announcement_talk_no_walk_insider_pilot_20260621/v87_lpm_regressions_20260621.csv`
- Insider window matches: `results/v87_announcement_talk_no_walk_insider_pilot_20260621/v87_insider_window_matches_20260621.csv`
