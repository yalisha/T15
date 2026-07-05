# T15 既有路线资料记录

日期：2026-06-22

## 1. 文件说明

本文件整理 T05、T13、T14 已有项目记录。这里尽量只记录已出现的状态、证据和边界，不新增选题判断。

## 2. T05：GenAI 披露相关路线

### 2.1 市场识别 / 市场反应

项目记录状态：

- v83 focal market-recognition gate：`NO_PASS`。
- v84 null diagnostics：`CHANNEL_MUTED`。

记录中的问题：

- 互动平台 GenAI Q&A 不构成干净资本市场事件；
- market reaction / investor recognition 证据不足；
- CAR、peer CAR、long-run reversal 等分支没有形成稳定主线。

与后续讨论相关的边界：

- 若继续使用资本市场 Y，需要新的外生或准外生 X；
- 原有“投资者识别可信 GenAI 披露”证据不足。

### 2.2 Peer CAR / 溢出股价反应

项目记录状态：

- 已归档。

记录中的问题：

- 结果脆弱；
- 行业和主题共同冲击影响解释；
- peer exposure 难以在结果发生前清晰界定。

### 2.3 Formal GenAI announcement no-walk x insider selling

项目记录状态：

- v87 主单元：`RED_LOW_POWER_MAIN_CELL`。

记录数据：

| item | value |
|---|---:|
| announcement no-walk post-12m TMT selling events | 12 |
| no-walk TMT selling rate | 11.88% |
| walk TMT selling rate | 11.76% |
| Fisher p-value | 1.000 |

记录中的问题：

- 主 cell 太小；
- walk / no-walk selling rate 几乎相同；
- 未形成支持 opportunistic insider-selling 叙事的证据。

### 2.4 公司侧预测 / 测量有效性

项目记录状态：

- v88 hard-clean CAC merge 可作为数据资产；
- type-proxy 方向有一定信号；
- OOF incremental prediction mixed / weak；
- v92 strong benchmark 后文本增量较小。

v92 记录摘要：

| outcome | recorded result |
|---|---|
| `future_any_cac_hard_12m` | annual text + prior channels 相对 strong base 的 AP 增量约 `0.0030` |
| `future_genai_service_cac_24m` | 同一 AP 增量约 `-0.0038` |
| blind-zone any-CAC 12m | 有正向 AP movement，但事件数为 48 |

记录中的边界：

- 当前更接近 measurement / predictive validity；
- 不能直接等同于因果披露论文；
- 如果后续使用 CAC，需要区分“验证 AI talk”与“真实 adoption X”。

### 2.5 CAC 数据资产记录

已涉及 CAC 类型：

- 生成式服务备案；
- 深度合成算法备案；
- 算法备案。

资料处理原则记录：

- 三类备案并重；
- 保留同一备案号跨批状态史；
- OCR 行需标记来源；
- 注销/变更不应在后处理阶段被简单覆盖；
- 无 CAC 或无验证证据只能写“未观察到”，不能写“无 AI 能力”。

## 3. T13：数据基础设施与成本病

项目记录状态：

- 该路线已被项目记录标为 killed / abandoned。

记录中的原因：

- digital infrastructure / computing infrastructure / cost disease 相关文献占用较高；
- 微观 pilot 失败或反向；
- 2022-2024 GenAI labor wave 对解释有污染；
- 宏观 broadband 结果为 null 或 pretrend 不佳；
- big-data pilot 指向与原设想不一致；
- IDC / computing-infrastructure 机制未支撑“服务业成本病缓解”故事。

后续若重新使用相关材料，需要改变研究问题，而不只是替换变量。

## 4. T14：数据交易所与可核验披露

项目记录状态：

- 未整体关闭；
- 当前更接近 disclosure behavior paper；
- 下游结果分支较弱。

可保留部分记录：

- 数据交易所可能诱导企业披露更多 institution-function-linked、verifiable 的数据经济内容；
- 这种效应在 prior data-washing exposure 较高企业中更相关；
- walk-the-talk / recognition 证据更适合作为 construct validity。

弱证据或未形成主线的分支：

| branch | recorded status |
|---|---|
| market reaction | null |
| analyst information environment | null 或 wrong-sign |
| debt contracting | failed |
| bond spread | power gate red |
| deed / listing / registration evidence | not main-ready |

后续若使用该路线，需要明确它是 disclosure behavior 还是 consequence design。

## 5. 跨项目共性记录

既有资料反复出现的设计问题：

- X 如果只是企业自愿文本，解释空间较大；
- 市场反应 Y 对弱披露事件不稳定；
- 自造文本 Y 需要成熟文献锚点和构念验证；
- 主 cell 太小会限制 heterogeneity 和机制检验；
- 中国样本中 digital transformation、ESG、green innovation、financing constraints 等组合非常拥挤；
- 新题需要先确认数据支持，而不是先写叙事。

## 6. 后续检索需要保留的事实

后续外部检索或讨论时，应保留以下事实：

- T05 市场识别分支记录为 `NO_PASS` / `CHANNEL_MUTED`；
- v87 insider selling 主 cell 事件数为 12，Fisher p=1.000；
- v92 强基准后 annual text 增量很小；
- CAC 可作为已整理数据资产，但是否能成为主 X 取决于成熟非文本 Y；
- T13 成本病线已有失败记录；
- T14 可作为披露行为线索，但市场/分析师/债务/债券后果证据弱。
