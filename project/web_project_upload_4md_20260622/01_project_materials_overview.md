# T15 项目资料概况

日期：2026-06-22

## 1. 文件用途

本文件只说明 T15 当前材料范围、已有资料来源和上传包结构。这里不对选题优先级做结论。

本上传包压缩为 4 个 Markdown：

1. `01_project_materials_overview.md`：项目资料范围和阅读顺序。
2. `02_prior_routes_record.md`：T05、T13、T14 既有路线的项目记录摘要。
3. `03_literature_scopus_summary.md`：UTD 文献池和 Scopus 关键词统计资料。
4. `04_candidate_settings_inventory.md`：候选 setting、可能 X/Y、待核验问题清单。

## 2. 当前任务背景

T15 是在若干 GenAI、数据基础设施、数据交易所相关经验选题探索之后形成的重新整理包。当前核心需求是：

```text
整理既有证据和文献线索，供后续检索和讨论新的经验研究 setting。
```

本包不是完整数据仓库，也不包含原始回归结果文件。它只提取了当前讨论需要的摘要信息。

## 3. 已有项目资料来源

### 3.1 T05 相关资料

主题范围：

- 上市公司 GenAI 披露；
- 互动平台 GenAI 问答；
- CAC 生成式服务、深度合成算法、算法备案；
- 公司侧后续 AI 行动锚点；
- 市场反应、peer CAR、insider selling、预测有效性等分支。

本包摘录的 T05 资料包括：

- v83 market-recognition gate；
- v84 channel diagnostics；
- v87 no-walk insider selling；
- v88 hard-clean CAC merge；
- v92 annual-report strong benchmark。

### 3.2 T13 相关资料

主题范围：

- 数字基础设施；
- 算力 / broadband / big data；
- 服务业成本病；
- TFP 或成本效率相关机制。

本包只记录该路线的项目状态和失败原因摘要，不展开原始模型。

### 3.3 T14 相关资料

主题范围：

- 数据交易所；
- 数据经济披露；
- institution-function-linked / verifiable disclosure；
- 市场、分析师、债务、债券等后果分支。

本包只记录项目当前可保留部分和弱证据分支。

### 3.4 UTD 文献资料

本地 UTD 2026 export 摘要：

- 原始子集合并行数：459；
- 去重后 working items：415；
- 学科范围：管理科学、工商管理/战略、金融、会计、信息系统、营销、Operations Research。

本上传包不附完整 `.bib` 和 `.csv`，只整理文献簇和主题线索。

### 3.5 Scopus 导出资料

Scopus 原始导出：

```text
/Users/mac/computerscience/23实证选题探索/T15/bib/export_e98d0c62-d3ba-4d58-8745-d9940c4e4dca_2026-06-21T225808.975439675.csv
```

原始导出概况：

- 12,027 条记录；
- 45 个字段；
- 年份范围：2025-2026；
- 来源数：30；
- 作者关键词覆盖：11,730 条，占 97.5%；
- Index Keywords 覆盖：4,058 条，占 33.7%。

后续整理中另做了一个管理/金融/IS/创新目标来源子样本：

- 9,119 条记录；
- 15 个来源；
- 年份范围：2025-2026；
- 作者关键词覆盖：8,970 条，占 98.4%；
- Index Keywords 覆盖：1,553 条，占 17.0%。

## 4. 阅读顺序

建议按以下顺序阅读：

1. `01_project_materials_overview.md`
2. `02_prior_routes_record.md`
3. `03_literature_scopus_summary.md`
4. `04_candidate_settings_inventory.md`

如果只需要做网页端深度研究，可从第 3 和第 4 个文件开始。

## 5. 本包未包含的内容

本包不包含：

- 原始 Stata / Python 脚本；
- 原始 regression output；
- 完整 Scopus CSV；
- 完整 UTD BibTeX；
- 完整 Zotero 资料；
- 图网络 GraphML；
- 所有中间 CSV 表。

如后续需要核验，可回到本地项目目录查找原始资料。

## 6. 需要外部核验的事项

以下事项未在本包内完成核验：

- 最新 AJG / ABS 星级；
- 各期刊 2025-2026 最新主题偏好；
- 具体候选 setting 的最近邻已发表论文；
- 候选 X 的真实制度时点；
- 候选 Y 的可获得数据源；
- 样本规模、treated/control 支持度和 pretrend。
