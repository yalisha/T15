# T14：数据交易所设立与企业数据要素披露的可验证化

> Data Exchanges and Verifiable Data-Economy Disclosure: Evidence from Firms with Prior Data-Washing Exposure
> 2026-06-17 由 `0做完了/15会计研究/v3` 整体迁入，提升为 23 选题探索正式子项目。
> 当前定位：**披露行为论文**（经济后果臂已止损）。

## 题目与识别

- **X**：城市数据交易所 / 数据交易平台设立（staggered DID）。
- **识别（命门，区别于裸城市 DID）**：`DID_city × 企业事前 data-washing 暴露`（2016–17 年报数据叙事注水程度，time-invariant）+ firm FE + city-year FE。城市选址内生被 city-year FE 吸收，识别来自同城内事前注水暴露不同的企业之差分。主暴露 `dx_wstr17`（严）/ `dx_wany17`（宽）。
- **样本**：中国 A 股非金融，2018–2025，firm-year。

## 当前结论（2026-06-17）

- **B 主线成立**：数据要素披露"可验证化"——年报中贴近交易所制度功能的可核验表达（挂牌 / 登记 / 评估 / 入表 / 数据资产 / 交易 / 估值，`asset_trade_kw`）上升，事前注水暴露企业更明显。baseline +0.092、pre 0.128、post 1.3e-12，2024 三处理稳健。
- **决战排除注水（A 否决）**：曾考虑"注水 / 可验证性稀释"批判故事；剂量反应检验否决——干净度量在高数据叙事子样本里负号消失转正，全样本负号是低 / 零叙事样本的构成 artifact，非真注水。A 留作"排除竞争性解释"一节。
- **经济后果臂双 null 止损**：①披露窗口 |CAR|（à la Hope 2016）干净 null（N≈1.8 万充足、符号随规格翻、事件 pre/post 不显著）；②分析师信息环境（分歧 / 准确度 / 跟踪）null 且符号系统反向。两个理论最对口渠道都不成立。
- **定位**：披露行为论文。"披露变了但市场 / 分析师没反应"诚实讲成"制度合规驱动、信息增量有限"，不假装有经济后果。天花板中文核心 / AJG2。
- **下一步**：深度研究找新 Y（报告放 obsidian `数据相关实证/深度研究/`），或直接推 B 投稿。

## 关键文件

- 论文框架：`docs/research_memos/paper_outline_verifiable_disclosure_20260616.md`
- 决战（排除注水）：`docs/research_memos/washing_decisive_test_20260616.md` + `results/stata/washing_decisive_test_20260616_dose_response_main.csv`
- 经济后果 pilot：`docs/research_memos/market_reaction_pilot_20260616.md`、`docs/research_memos/analyst_info_env_pilot_20260616.md`
- B 主线既有结果：`results/stata/did_data_exchange_verifiable_disclosure_pro_v1.csv` + `docs/research_memos/data_exchange_verifiable_disclosure_pro_checks_20260506.md`
- 主面板：`results/data/did_data_exchange_specificity_gate_v2_20260616_panel.dta`（键 `Stkcd + year_num`）
- obsidian 同步（框架图 + 大纲 + 深度研究）：`/Users/mac/Documents/Obsidian Vault/数据相关实证/`

## 不可越界（沿用）

1. 不主打 TobinQ / SYNCH / PriceDelay（拥挤定价效率路线）。
2. 不说"数据交易所治理了虚假陈述"，只说"事前注水暴露企业调整披露结构、增加可核验表达"。
3. 经济后果双 null 已止损，不再跑新后果渠道（除非深度研究找到更对口的新 Y）。
4. 可验证化测度借 Hope, Hu & Lu (2016) 概念，但主 Y 是制度功能贴近表达，非通用 NER specificity（NER 数值锚点密度已被决战证伪为构成 artifact）。

## 数据与脚本

- 外部数据：22 interim（`0暂时不做了/22数据要素与AI溢出/data/interim/`，日收益 / 分析师 / 财务等），脚本内以绝对路径引用。
- 本机无 Stata binary，回归用 `pyfixest` 复刻 `reghdfe`（已校验系数 / SE / p 一致）；正式稿用 Stata / R 复核。
- 旧 v3 早期探索（NarrHardGap mismatch X 等）已被当前 data-washing 暴露 × 可验证化主线取代；历史脚本 / memo 仍留 `src/`、`docs/` 供追溯。

## 目录

- `src/python/`、`src/stata/`：构造与回归代码。
- `docs/research_memos/`：决策 memo（含决战、pilot、框架）。
- `docs/handoff/`：派 Codex 的 handoff。
- `results/data/`、`results/stata/`：面板与回归输出。
- `bib/`：文献。
