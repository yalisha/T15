# T05: 中国上市公司 GenAI 披露承诺度与后续真实 AI 行动

更新时间：2026-06-21

## 当前状态

| run | 结论 | 含义 |
|---|---|---|
| v83 focal market-recognition | `NO_PASS` | 市场识别故事不过关 |
| v84 null diagnostics | `CHANNEL_MUTED` | 互动平台 GenAI 问答本身弱定价 |
| v85 company truth minimal gate | `NO_PASS_YET` | 公司侧预测有预备信号，但两个卡口尚未完成 |
| v86b QA text prediction | `PROMISING_MIXED_PENDING` | blind-public 预测信号有希望，但 hard-broad / time split 仍弱 |
| v87 announcement no-walk insider selling | `RED_LOW_POWER_MAIN_CELL` | 公告后果/机会主义减持线不应继续扩 |
| v88 CAC hard-clean OOF | `AMBER_DESCRIPTIVE` | CAC hard-clean merge 通过；type-proxy 方向保留，但 hard-clean CAC 的 OOF 增量弱于旧 alias |

**T05 不再是市场反应论文，也不应继续扩后果 Y。** 当前唯一可继续路线：

```text
互动平台 GenAI 回答具体度（commit_ord / T3）
-> 后续真实 AI 行动锚点（CAC 备案 / 严格 GenAI 招聘）
只能写 predictive / descriptive / measurement validity，不写因果，不写投资者识别。
```

## 当前可执行下一步

v88 已完成第 1 关：三类 CAC refresh 已 hard-clean merge 回 firm-event，并重算旧 alias vs 新 hard-clean Y。当前只剩第 2 关；不过不继续建设：

```text
1. 用 results/v85_company_truth_minimal_gate_20260618/qa_v85_construct_validity_workbench_20260618.csv
   做 60-100 条人工 D*，计算 CAC hard / hiring / two-anchor PPV。
```

不要做 v88b 调参；如果 D* PPV 不过，T05 降级为测量资产/描述性证据，不另找后果 Y。

## 关键文件

| 用途 | 文件 |
|---|---|
| 项目行动准则 | `CLAUDE.md` |
| 2026-06-21 整合判断 | `codex_handoff/qa_text_prediction/08_t05_integrated_prediction_path_summary_20260621.md` |
| v88 下一步 handoff | `codex_handoff/qa_text_prediction/06_handoff_v88_cac_hardclean_merge_and_oof_recompute_20260621.md` |
| v88 hard-clean findings | `codex_handoff/qa_text_prediction/07_v88_findings_20260621.md` |
| v88 输出目录 | `results/v88_cac_hardclean_merge_20260621/` |
| v88 run doc | `docs/empirical_runs/150_v88_cac_hardclean_oof_20260621.md` |
| v88 脚本 | `scripts/build_v88_cac_hardclean_merge_20260621.py`; `scripts/run_v88_oof_recompute_hardclean_20260621.py` |
| v85 findings | `codex_handoff/market_recognition_ajg3/03_company_truth_minimal_gate_findings_20260618.md` |
| v85 脚本 | `scripts/run_v85_company_truth_minimal_gate_20260618.py` |
| v85 输出 | `results/v85_company_truth_minimal_gate_20260618/` |
| v85 run doc | `docs/empirical_runs/146_v85_company_truth_minimal_gate_20260618.md` |
| v84 市场线 null 诊断 | `codex_handoff/market_recognition_ajg3/02_null_diagnostics_findings_20260618.md` |
| v87 公告 no-walk × 减持 RED | `codex_handoff/talk_no_walk_opportunism/02_announcement_talk_no_walk_insider_findings_20260621.md` |
| CAC refresh（三类，2026-06-17）| `data/interim/cac_all_filing_records_refresh_20260617.csv` |
| 主分析面板 v11 | `results/v11_consolidated_dataset_20260615/qa_v11_consolidated_analysis_panel_20260615.csv.gz` |
| v14 回归 battery | `results/v14_reduced_form_battery_20260616/` |

## 辅助仓库

- Qian 供应商复刻：`../23-T05-qian-supplier-replication-cn`
- GenAI 资本市场文献精读：`../23-T05-genai-capital-markets-reading`

## 历史记录

- peer 市场反应线历史（v6 主结果、peer validity 全套、2026-05-24 至 2026-06-14）：`docs/history/t05_peer_line_archive.md`
- 承诺度线第十二–二十四轮 round-by-round 记录：`docs/history/t05_rounds_archive.md`
- peer 线否决 postmortem：`docs/empirical_runs/136_peer_returns_postmortem_20260614.md`
