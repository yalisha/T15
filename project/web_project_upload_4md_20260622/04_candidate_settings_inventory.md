# T15 候选 Setting 资料表

日期：2026-06-22

## 1. 文件说明

本文件把目前讨论过的候选 setting 整理成资料表。以下内容不是推荐排序，只是供后续检索、核验和讨论使用。

每个 setting 包含：

- possible X；
- possible Y；
- possible sample；
- possible design；
- nearest literature cluster；
- data questions；
- first pilot checks。

## 2. 候选 setting 资料表

### 2.1 AI in accounting / reporting production

Possible X:

- firm exposure to GenAI tools；
- auditor exposure to GenAI tools；
- reporting workflow AI rollout；
- AI task exposure in accounting or reporting work；
- software platform AI feature adoption。

Possible Y:

- reporting timeliness；
- audit delay；
- restatement；
- disclosure processing cost；
- reporting complexity；
- filing error；
- numerical consistency。

Possible sample:

- listed firms；
- audit firms / audit offices；
- financial reporting events；
- firm-year or firm-quarter panel；
- industry by AI task exposure panel。

Possible design:

- DID；
- event study；
- staggered adoption；
- exposure-based design。

Nearest literature cluster:

- Human + AI in accounting；
- generative AI in financial reporting；
- AI numerical reasoning / look-ahead bias；
- analyst or reporting processing-cost literature。

Data questions:

- adoption / exposure 能否被观察？
- exposure 是否早于 Y？
- audit delay、restatement、filing quality 数据是否可得？
- 是否能区分 AI 工具影响与一般数字化水平？

First pilot checks:

- adoption / exposure proxy 覆盖率；
- treated/control 数量；
- Y 的非零率和分布；
- pretrend；
- placebo date。

### 2.2 Platform-level LLM displacement

Possible X:

- ChatGPT entry；
- platform AI assistant rollout；
- AI summary / AI answer feature；
- LLM referral changes；
- category-level exposure to LLM substitution。

Possible Y:

- user contribution；
- traffic；
- answer volume；
- answer quality；
- content creation；
- seller conversion；
- review volume；
- review helpfulness。

Possible sample:

- Q&A platforms；
- e-commerce platforms；
- knowledge communities；
- search / referral traffic；
- product or category panels；
- daily or weekly panel data。

Possible design:

- pre/post；
- treated category vs control category；
- topic exposure design；
- platform-level event study；
- interrupted time series。

Nearest literature cluster:

- ChatGPT and user-generated Q&A platforms；
- ChatGPT referrals to e-commerce；
- AI disclosure labels in social media；
- visual content generation in digital advertising。

Data questions:

- 平台数据是否能爬取或购买？
- 是否有明确 rollout date？
- 是否能构造 less-exposed control？
- Y 是否有足够频率和稳定定义？

First pilot checks:

- 抽样 2-3 个平台或类目；
- 确认历史页面或流量数据可得；
- 检查 pre-period outcome trend；
- 画 treated/control raw trend。

### 2.3 Privacy / data regulation

Possible X:

- PIPL；
- Data Security Law；
- cross-border data rule；
- platform data access restriction；
- industry data governance pilot；
- privacy compliance enforcement。

Possible Y:

- internal information quality；
- operational efficiency；
- data sharing；
- fintech lending；
- forecast accuracy；
- management forecast quality；
- disclosure processing；
- customer acquisition / retention。

Possible sample:

- data-intensive listed firms；
- platform firms；
- fintech firms；
- firms with high personal-data exposure；
- industry-region panel。

Possible design:

- regulation timing DID；
- pre-period exposure interaction；
- affected industry vs less affected industry；
- region or platform-specific enforcement variation。

Nearest literature cluster:

- modern privacy regulation and internal information quality；
- behavioral data leakage；
- bargaining over data and analytics；
- privacy-preserving data fusion。

Data questions:

- 哪个法规或细则有清晰时点？
- 受影响主体如何定义？
- 是否几乎所有公司同时受影响？
- pre-period data intensity 如何测量？

First pilot checks:

- 列出法规时点；
- 构造 exposure score；
- 做 treated/control 数量表；
- 检查 Y 的 pretrend。

### 2.4 CAC / administrative AI registry as adoption X

Possible X:

- CAC 生成式服务备案；
- 深度合成算法备案；
- 算法备案；
- 备案状态变化；
- 备案批次 timing。

Possible Y:

- AI hiring；
- product launch；
- software copyright；
- patents；
- procurement；
- business model change；
- revenue composition；
- supplier/customer network change。

Possible sample:

- CAC filing firms；
- matched listed firms；
- platform firms；
- software / internet / manufacturing firms；
- firm-event or firm-year panel。

Possible design:

- filer vs non-filer；
- event study around filing；
- matched DID；
- industry-year controls；
- stacked event design。

Nearest literature cluster:

- real AI adoption；
- regulation / registry；
- technology adoption；
- corporate innovation；
- platform / algorithm governance。

Data questions:

- CAC filer 与上市公司匹配率是多少？
- filer 是否集中在少数行业？
- filing date 是否可用于 treatment timing？
- Y 是否是非文本成熟 outcome？
- 是否能识别状态变更？

First pilot checks:

- CAC firm-name matching；
- treated event count；
- industry distribution；
- post-treatment Y 非零率；
- matched control quality。

### 2.5 AI governance / cybersecurity disclosure

Possible X:

- cybersecurity investment disclosure；
- AI governance disclosure；
- security incident filing；
- algorithm accountability requirement；
- audit or assurance rule related to AI / cyber risk。

Possible Y:

- cost of capital；
- incident risk；
- audit attention；
- analyst processing；
- litigation risk；
- supplier/customer trust；
- risk disclosure quality。

Possible sample:

- listed firms；
- data-intensive firms；
- firms with cybersecurity disclosure；
- firms affected by AI governance rules；
- incident-level records。

Possible design:

- mandate/event DID；
- affected vs less affected firms；
- incident event study；
- exposure by cyber risk or data intensity。

Nearest literature cluster:

- cybersecurity investment disclosure and cost of capital；
- litigation disclosure；
- analyst processing cost；
- hard-anchored disclosure literature。

Data questions:

- disclosure 是自愿还是强制 / 准强制？
- incident 或 investment disclosure 是否结构化可取？
- Y 与 X 的机制距离是否近？
- 是否能避免把治理能力和披露选择混在一起？

First pilot checks:

- disclosure sample size；
- rule / mandate timing；
- incident matching；
- Y availability；
- pretrend and placebo。

### 2.6 Algorithmic pricing / platform market design

Possible X:

- platform pricing rule；
- recommender algorithm change；
- platform quality-control policy；
- algorithmic pricing adoption；
- seller ranking rule。

Possible Y:

- price dispersion；
- sales；
- seller exit；
- liquidity；
- consumer welfare；
- review / complaint；
- product visibility。

Possible sample:

- platform sellers；
- product categories；
- daily product panel；
- search ranking records；
- review and sales proxies。

Possible design:

- platform policy event；
- category-level exposure；
- seller-level panel；
- treated category vs control category；
- discontinuity around policy threshold。

Nearest literature cluster:

- platform quality control；
- algorithmic pricing；
- e-commerce；
- platform market design；
- online reviews。

Data questions:

- 平台规则变化是否公开可验证？
- 交易数据或 proxy 是否可得？
- 是否能追踪 seller / product panel？
- 是否有足够 pre-period？

First pilot checks:

- 找 1 个规则变化；
- 确认页面历史数据；
- 抽样类目；
- 做日/周 outcome trend。

### 2.7 Labor demand and managerial expertise under AI

Possible X:

- AI exposure by occupation；
- AI exposure by task；
- firm AI tool rollout；
- AI procurement；
- regional access to AI tools；
- industry AI adoption。

Possible Y:

- managerial hiring；
- skill demand；
- wage structure；
- training；
- job posting composition；
- managerial expertise demand；
- organizational restructuring。

Possible sample:

- job postings；
- firm-year hiring panel；
- occupation-region panel；
- listed firms linked to recruitment data；
- industry by occupation panel。

Possible design:

- exposure-based DID；
- high vs low AI-exposed occupations；
- pre/post ChatGPT or enterprise rollout；
- firm exposure by task composition。

Nearest literature cluster:

- AI adoption and managerial expertise；
- human capital；
- employment；
- organization and technology adoption。

Data questions:

- 招聘数据是否可得？
- job posting 能否匹配 firm？
- AI exposure dictionary 是否可复现？
- managerial skill demand 是否可被清楚识别？

First pilot checks:

- 数据源覆盖；
- firm matching rate；
- occupation classification；
- AI skill keyword validity；
- pre/post trend。

### 2.8 Supply chain digital adoption / resilience

Possible X:

- digital logistics adoption；
- procurement platform adoption；
- blockchain traceability；
- AI forecasting adoption；
- supplier management system rollout；
- platform quality-control rule。

Possible Y:

- supplier resilience；
- delivery delay；
- inventory；
- sales volatility；
- supplier exit；
- supply chain concentration；
- customer-supplier relationship stability。

Possible sample:

- customer-supplier pairs；
- platform suppliers；
- listed firms and disclosed suppliers；
- product logistics panel；
- manufacturing firms。

Possible design:

- treated supplier/customer pair DID；
- adoption event study；
- platform rule exposure；
- matched firm-pair panel。

Nearest literature cluster:

- supply chain resilience；
- technology adoption；
- dynamic capabilities；
- e-commerce；
- operations / platform market design。

Data questions:

- X 是否可验证？
- supply-chain relationship 是否有年份或更高频数据？
- Y 是否可观察且不是文本披露？
- platform 或 logistics data 是否能获得？

First pilot checks:

- 找到可观察 adoption event；
- 匹配供应链关系；
- 统计 treated pairs；
- 检查 Y 的频率和 missingness。

## 3. 待外部检索核验的共同问题

对每个 setting，后续需要核验：

1. 最近 3 年是否已有非常近的 UTD / AJG3 / AJG4 论文。
2. X 是否有公开可核验的制度、平台或采纳事件。
3. Y 是否已有成熟文献度量。
4. 数据能否在本地或公开渠道获得。
5. treated/control 是否有足够样本。
6. pretrend 是否可以做。
7. 是否能在 7 天内完成第一轮 pilot。

## 4. 期刊相关待核验项

后续需核验最新 AJG / ABS 状态和主题匹配：

| journal / source | current use in this package | to verify |
|---|---|---|
| Finance Research Letters | Scopus 高频来源；导师资源相关 | 最新 AJG / ABS；适合短金融实证的主题 |
| International Review of Economics and Finance | Scopus 高频来源；导师资源相关 | 最新 AJG / ABS；数字经济/绿色金融拥挤度 |
| International Review of Financial Analysis | Scopus 高频来源；导师资源相关 | 最新 AJG / ABS；公司金融/信息环境主题 |
| Emerging Markets Finance and Trade | Scopus 高频来源；导师资源相关 | 最新 AJG / ABS；新兴市场中国样本主题 |
| Technological Forecasting and Social Change | innovation / technology adoption 高频来源 | 最新 AJG / ABS；AI/innovation 近作 |
| Technovation | innovation / technology management 来源 | 最新 AJG / ABS；AI/knowledge/innovation 近作 |
| Internet Research | IS/platform 来源 | 最新 AJG / ABS；platform / social media 近作 |
| Information and Management | IS 来源 | 最新 AJG / ABS；AI / platform performance 近作 |
| Decision Support Systems | IS / decision 来源 | 最新 AJG / ABS；AI / DSS / e-commerce 近作 |
| Asia Pacific Journal of Management | management / Asia-Pacific 来源 | 最新 AJG / ABS；中国管理样本近作 |
| International Business Review | IB 来源 | 最新 AJG / ABS；dynamic capabilities / emerging markets |
| Industry and Innovation | innovation / industry 来源 | 最新 AJG / ABS；technology adoption / manufacturing |
| Government Information Quarterly | digital government 来源 | 最新 AJG / ABS；AI governance / public sector |

## 5. 输出资料需求

若交给外部模型或研究助手，建议要求其返回资料型结果：

- 每个 setting 最近邻论文清单；
- 每篇论文的 X、Y、sample、design、data；
- 候选 setting 的可用数据源；
- 最新期刊星级核验；
- 可能的 treatment event list；
- 每个 setting 的第一轮 pilot 所需变量表。
- 与抽象选题建议相比，本包更需要可核验资料清单。
