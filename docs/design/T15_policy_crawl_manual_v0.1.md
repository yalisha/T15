# T15 场景开放政策爬取任务书与编码手册 v0.1

日期：2026-06-23  
用途：用于指导 Codex / 爬虫模型 / 人工助手收集“地方政府 AI 场景开放”政策事件，形成可用于实证设计的政策事件库。

---

## 0. 本文件的目的

本文件不是论文实验设计稿，而是**政策数据采集与编码手册**。目标是先建立一个可回归的政策事件表，服务于以下研究主线：

> 当 AI 降低个体创业成本后，地方政府“场景开放”能否为 AI 微型创业提供真实需求支撑，从而推动 AI 一人企业 / 微型企业从低成本进入走向真实需求响应？

2026 可发版的核心不是 firm-level 12 个月转化，而是：

\[
ScenarioOpen \rightarrow AIEntry / SoloAIEntry \rightarrow CityLevelDemandResponse
\]

其中，`CityLevelDemandResponse` 以城市 / 区县层面的 AI 政府采购中标数量和金额为主。

---

## 1. 总体数据策略

本项目不要求一开始做全国全量。建议采用：

**全国轻量政策库 + 重点区域深度政策库。**

| 层级 | 目的 | 数据要求 |
|---|---|---|
| 全国轻量政策库 | 说明政策扩散背景，避免“挑城市”质疑 | 收集政策标题、地区、日期、政策类型、是否场景开放 |
| 重点区域深度政策库 | 用于主回归和机制分析 | 精确编码场景数量、预算、采购链接、质量评分、层级 |
| 后续扩展库 | 2027 firm-level conversion | 匹配中标企业、CAC、软著、专利、存续、增资 |

第一轮优先区域：

1. 广东：深圳龙华、东莞、广州、佛山、惠州、中山等。
2. 长三角：上海徐汇、苏州工业园、南京、无锡、杭州、宁波、绍兴等。
3. 安徽：合肥庐阳、合肥高新区、芜湖、马鞍山等。
4. 湖北 / 四川 / 成渝：武汉、成都、重庆部分区县、绵阳、德阳等。
5. 备选补样本：山东、福建、江苏其他城市、浙江其他城市。

---

## 2. “场景开放”的操作化定义

本文将“场景开放”定义为：

> 地方政府、公共部门、国企平台、开发区管委会或官方产业平台，将具体 AI 应用需求以场景清单、需求清单、揭榜挂帅、应用场景项目、首试首用、供需对接等形式公开释放，并允许外部企业参与测试、试点、交付、申报或中标。

它必须是**真实需求的清单化 / 项目化 / 可申报化释放**，不能只是泛泛说“支持人工智能应用”。

---

## 3. 政策分类与 treatment 编码

### 3.1 主编码：scenario_grade

| scenario_grade | 定义 | 是否进入主 treatment |
|---:|---|---|
| 0 | 无 AI / OPC / 场景相关政策 | 否，普通 control |
| 1 | 有 AI / OPC / 算力券 / 社区 / 免租等政策，但没有明确场景开放 | 否，核心 control |
| 2 | 政策中提到“开放应用场景”等表述，但没有清单、数量、项目名称、申报机制 | 弱 treatment，只用于稳健性 |
| 3 | 发布明确场景清单、需求清单、揭榜挂帅项目或应用场景项目，有场景名称、数量、方向或申报机制 | 是，主 treatment |
| 4 | 场景清单进一步绑定预算、采购、首试首用、中标、公示或示范项目 | 是，高质量 treatment |

主回归中，建议定义：

```text
ScenarioOpen = 1 if scenario_grade >= 3
HighQualityScenario = 1 if scenario_grade == 4
```

### 3.2 不应被编码为场景开放的情况

以下政策或活动不能单独编码为 `ScenarioOpen = 1`：

- 单纯建设 OPC 社区 / 超级个体社区；
- 单纯发放算力券、模型券、语料券、Token 券；
- 单纯免租、创业补贴、人才补贴；
- 单纯举办创业大赛、路演、培训；
- 泛泛发布“人工智能+行动方案”，但没有场景清单或需求清单；
- 企业自己发布的应用案例；
- 媒体报道中提到“场景”，但没有官方文件或官方平台佐证；
- 只有会议发言，没有可追溯文件、清单、申报公告或项目页面。

这些可以编码为政策控制变量，如 `has_compute_voucher`、`has_opc_community`、`has_rent_subsidy`，但不能作为主 treatment。

---

## 4. 政策层级与处理单元匹配

政策层级必须和实证处理单元一致，不能把区县政策粗暴当作整个城市政策。

| policy_level | 示例 | treatment 单元 | 备注 |
|---|---|---|---|
| national | 国务院、部委 | 不作为主 treatment | 作为背景或时间冲击 |
| provincial | 省级 AI / OPC 方案 | 不作为主 treatment | 可作为省份×月份 FE 或背景控制 |
| city | 市级场景清单 | 城市×月 | 可进入城市面板 |
| district | 区县场景清单，如龙华、庐阳 | 区县×月 | 不应直接扩大为全市 treated |
| park | 园区 / 开发区政策 | 园区×月；若企业地址无法精确到园区，则归属所在区县×月 | 需在备注中标明可能稀释 |

若政策是区县 / 园区级，但后续企业注册数据只能做到城市级，则需要同时保留：

```text
treated_precise_unit = district / park
city_level_imputed_treatment = 1
imputation_warning = 1
```

城市级归并结果只能作为稳健性或探索结果，不能作为最强识别。

---

## 5. 政策日期规则

优先使用以下日期：

1. 官方政策文件发布日期；
2. 官方申报公告发布日期；
3. 场景清单公开发布日期；
4. 若只有生效日期，则使用生效日期；
5. 若只有新闻报道日期，且能确认官方政策存在，可暂用新闻日期并标记 `date_source = media_report`；
6. 会议日期、签约日期、路演日期原则上不作为政策日期，除非该会议同步发布了正式清单或申报公告。

字段建议：

```text
policy_date
policy_month
date_source
effective_date
announcement_date
source_confidence
```

---

## 6. 爬取来源优先级

### 6.1 高可信来源

优先爬取：

- 地方人民政府官网；
- 发改委官网；
- 工信局 / 经信局官网；
- 科技局官网；
- 数据局 / 大数据局官网；
- 开发区 / 高新区 / 管委会官网；
- 公共资源交易中心；
- 中国政府采购网；
- 官方申报平台；
- 官方政务微信公众号，但必须保留原文链接或截图。

### 6.2 中可信来源

可作为线索，但需要官方核验：

- 地方日报、官方媒体；
- 产业园区新闻；
- 国企平台招商页面；
- 行业协会网站；
- 产业服务平台。

### 6.3 低可信来源

只能作为 seed，不能作为最终证据：

- 商业媒体；
- 公众号转载；
- 第三方政策汇总；
- opcquan / opcgate / 白皮书 / 行业报告；
- 自媒体文章。

---

## 7. 搜索关键词

### 7.1 核心关键词

每个地区名与以下关键词组合检索：

```text
人工智能 场景清单
人工智能 应用场景 清单
AI 场景开放
大模型 场景清单
大模型 应用场景
生成式人工智能 应用场景
智能体 应用场景
AIGC 应用场景
揭榜挂帅 人工智能
揭榜挂帅 大模型
需求清单 人工智能
供需对接 人工智能 场景
首试首用 人工智能
首购首用 人工智能
应用场景项目 人工智能
场景机会清单 人工智能
场景开放清单 人工智能
```

### 7.2 OPC / 超级个体相关关键词

```text
OPC 场景
OPC 应用场景
超级个体 场景
AI 超级个体 场景
一人公司 人工智能 场景
AI 一人公司 政策
OPC 创业生态 场景
超级个体 社区 场景清单
```

### 7.3 组合搜索模板

以城市或区县为单位组合：

```text
"{地区名}" "人工智能" "场景清单"
"{地区名}" "大模型" "应用场景"
"{地区名}" "揭榜挂帅" "人工智能"
"{地区名}" "需求清单" "AI"
"{地区名}" "首试首用" "人工智能"
"{地区名}" "超级个体" "场景"
"{地区名}" "OPC" "场景"
site:{政府域名} 人工智能 场景清单
site:{政府域名} 揭榜挂帅 大模型
site:{公共资源交易中心域名} 人工智能 中标
site:{政府采购域名} 大模型 中标
```

---

## 8. 输出文件结构

爬取结束后至少输出以下 CSV。

### 8.1 raw_policy_sources.csv

原始来源表，一条来源一行。

| 字段 | 说明 |
|---|---|
| source_id | 来源唯一 ID |
| crawl_date | 爬取日期 |
| region_name | 地区名 |
| province | 省份 |
| city | 城市 |
| district | 区县 |
| park | 园区 |
| source_title | 来源标题 |
| source_url | 来源链接 |
| source_domain | 来源域名 |
| source_type | gov / bureau / park / media / third_party |
| publish_date_raw | 页面原始日期 |
| html_path / pdf_path | 本地保存路径 |
| text_path | 提取后的正文路径 |
| search_query | 搜索关键词 |
| notes | 备注 |

### 8.2 policy_event_clean.csv

清洗后的政策事件表，一条政策事件一行。

| 字段 | 说明 |
|---|---|
| event_id | 政策事件 ID |
| province | 省份 |
| city | 城市 |
| district | 区县 |
| park | 园区 |
| policy_level | national / provincial / city / district / park |
| policy_title | 政策标题 |
| policy_date | 政策日期 |
| policy_month | 政策月份 |
| date_source | release / effective / announcement / media_report |
| scenario_grade | 0–4 |
| scenario_open | scenario_grade >= 3 |
| high_quality_scenario | scenario_grade == 4 |
| scenario_count | 场景数量 |
| scenario_budget | 预算金额 |
| policy_type | scenario_list / demand_list / challenge / first_use / supply_demand_match / other |
| procurement_linked | 是否绑定采购或中标 |
| application_deadline | 是否有申报截止 |
| responsible_department | 是否有责任单位 |
| result_disclosure | 是否有结果公示 |
| has_opc_policy | 是否同时有 OPC / 超级个体政策 |
| has_opc_community | 是否建 OPC 社区 |
| has_compute_voucher | 是否有算力券 / 模型券等 |
| has_rent_subsidy | 是否有免租 |
| has_startup_reward | 是否有创业奖励 |
| source_id | 对应 raw source |
| source_confidence | A / B / C / D |
| coder_notes | 编码说明 |

### 8.3 scenario_quality_scores.csv

政策质量评分表。

| 字段 | 说明 |
|---|---|
| event_id | 政策事件 ID |
| has_named_scenarios | 有具体场景名称 |
| has_scenario_count | 有数量 |
| has_budget | 有预算 |
| has_application_channel | 有申报入口 |
| has_deadline | 有 deadline |
| has_procurement_link | 有采购 / 中标 / 首单 |
| has_responsible_department | 有责任单位 |
| has_result_disclosure | 有结果公示 |
| quality_score | 加总得分 |
| quality_tier | low / medium / high |

建议质量分：

```text
quality_score = has_named_scenarios
              + has_scenario_count
              + has_budget
              + has_application_channel
              + has_deadline
              + has_procurement_link
              + has_responsible_department
              + has_result_disclosure
```

高质量场景：

```text
high_quality_scenario = 1 if quality_score >= 4 and has_procurement_link == 1
```

### 8.4 crawl_log.csv

记录每一步爬取过程，便于复现。

| 字段 | 说明 |
|---|---|
| crawl_id | 爬取批次 |
| crawl_date | 日期 |
| target_region | 目标地区 |
| search_query | 搜索式 |
| engine / source | 搜索引擎或官网 |
| num_results | 搜索结果数 |
| num_downloaded | 下载数 |
| num_candidate_policy | 候选政策数 |
| num_valid_scenario | 有效场景开放数 |
| error_message | 错误 |
| next_action | 下一步 |

---

## 9. 来源可信度编码

| source_confidence | 定义 | 是否可用于主样本 |
|---|---|---|
| A | 官方政策文件、官方申报公告、官方场景清单、公共资源交易中心公告 | 是 |
| B | 官方新闻稿或政务公众号，信息完整但非正式文件 | 可以，需稳健性剔除 |
| C | 地方媒体 / 产业平台，能指向官方政策但未找到原文 | 只作线索 |
| D | 第三方汇总 / 自媒体 / 无法核验来源 | 不进入主样本 |

主样本原则上使用 A 类和部分 B 类。C / D 只用于追溯。

---

## 10. 去重规则

同一政策可能在多个网站转载。去重原则：

1. 相同地区、相同标题、相同日期，视为同一政策；
2. 官方文件和媒体报道同时存在时，保留官方文件为主来源；
3. 同一政策的“解读稿”和“原文”同时存在时，原文为主，解读稿作为补充；
4. 同一城市分批发布多批场景清单，应保留为多个事件；
5. 同一政策同时包含 OPC、算力券、社区、场景清单，仍只生成一个 event，但控制变量全部编码。

---

## 11. 第一轮 pilot 前置闸门

### 闸 1：cell 大小先验

在大规模爬政策之前，先抽取 50–100 条 AI 政府采购中标公告，编码中标方：

| 字段 | 说明 |
|---|---|
| winner_name | 中标方 |
| winner_establish_year | 成立年份 |
| winner_age | 中标时企业年龄 |
| winner_registered_capital | 注册资本 |
| winner_shareholder_count | 股东数 |
| winner_one_person_llc | 是否一人有限责任公司 |
| winner_local | 是否本地企业 |
| project_amount | 金额 |
| project_ai_type | 大模型 / 智能体 / 算法 / 软件 / 系统集成 |

决策规则：

- 若 young winners（成立 0–3 年）占比足够，保留 young-firm procurement 作为机制；
- 若 one-person winners 为个位数，则不把 `solo_ai_win_count` 放入主表；
- 若微型企业 CAC 备案为个位数，则 CAC 降为 construct validity / robustness；
- 2026 版主 outcome 锁定城市级 AI procurement wins / amount。

### 闸 2：A/B 共同支撑检验

收集 A 组和 B 组政策前协变量：

| 变量 | 说明 |
|---|---|
| PreAIFirmStock | 2023/2024 政策前 AI 企业存量 |
| PreAIPatentStock | AI 专利存量 |
| GDP | GDP |
| Population | 人口 |
| FiscalSelfSufficiency | 财政自给率 |
| GovProcurementScale | 政府采购规模 |
| PreAIProcurement | 政策前 AI 采购中标 |
| PreCAC | 政策前 CAC 数 |
| PreGenAIAnnouncement | 政策前上市公司 GenAI 公告 |

决策规则：

- 若 A/B 共同支撑良好，主识别使用 A-vs-B DID；
- 若 B 组系统性偏弱且重叠不足，主识别降级为 within-treated dose × quality；
- A-vs-B 退为描述性或稳健性；
- 必须在论文中报告共同支撑图和 pre-period balance 表。

---

## 12. 主样本建议

第一轮不建议全国全量。建议：

```text
重点区域区县 / 城市 × 月面板，2023-01 至 2026-12。
```

最低样本要求：

| 项目 | 最低要求 |
|---|---:|
| treated policy events | 15 个左右 |
| treated 地区 | 10 个以上 |
| control 地区 | treated 的 2 倍以上 |
| pre-period | 至少 18–24 个月 |
| post-period | 至少 3–9 个月 |
| AI 采购中标 | 城市 / 区县聚合后不能几乎全为 0 |

---

## 13. 给后续实证的核心字段

政策爬取最终要能支持以下变量：

### 13.1 Treatment

```text
ScenarioOpen_{r,t}
ScenarioDose_{r,t}
ScenarioQuality_{r,t}
HighQualityScenario_{r,t}
ProcurementLinkedScenario_{r,t}
```

### 13.2 Control policies

```text
OPCPolicy_{r,t}
OPCCommunity_{r,t}
ComputeVoucher_{r,t}
RentSubsidy_{r,t}
StartupReward_{r,t}
AIActionPlan_{r,t}
```

### 13.3 Identification fallback

```text
A_vs_B_sample = scenario_open regions vs AI/OPC policy but no scenario regions
within_treated_sample = scenario_open regions only
dose_quality_variation = scenario_count, budget, quality_score, procurement_linked
```

---

## 14. 爬取验收标准

第一轮政策爬取完成后，应达到：

1. 至少 15–25 个有效 `scenario_grade >= 3` 的场景开放事件；
2. 每个事件有官方或准官方来源；
3. 每个事件至少有政策日期、地区、层级、标题、链接；
4. 至少 70% 的事件能编码 scenario_count 或 quality_score；
5. 能区分场景开放政策与泛 AI / OPC 支持政策；
6. 能区分市级、区县级、园区级；
7. 至少能构造 A 组和 B 组；
8. 对无法核验的事件单独标记，不进入主样本；
9. 所有网页 / PDF 原文应本地保存或记录可追溯链接。

---

## 15. 输出命名建议

建议目录结构：

```text
T15_policy_crawl/
  00_docs/
    policy_crawl_manual_v0.1.md
  01_raw_pages/
    html/
    pdf/
    screenshots/
  02_extracted_text/
  03_intermediate/
    raw_policy_sources.csv
    candidate_events.csv
  04_clean/
    policy_event_clean.csv
    scenario_quality_scores.csv
    crawl_log.csv
  05_reports/
    crawl_summary.md
    sample_balance_precheck.md
```

---

## 16. 最终提醒

本任务的关键不是“搜到很多政策”，而是搜到能进回归的政策事件。

一条好政策事件至少满足：

```text
有地区
有层级
有日期
有官方来源
能判断是否场景开放
能判断是否有真实需求/采购链接
能匹配城市或区县面板
```

如果只有“某地支持 AI 发展”这种口号，宁可不放入主 treatment。

---

# 附录：可直接复制给 Codex / 爬虫模型的任务 Prompt

见聊天中的 prompt 版本。建议把本文件与 prompt 一起给模型。
