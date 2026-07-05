# T15 实验设计方案：场景开放、AI 一人企业与生产性创业

日期：2026-06-23  
版本：v0.1 experimental design draft  
用途：用于本地数据核验、Codex 试跑、导师讨论与后续论文框架整理。

---

## 0. 一句话定位

本文研究：**当 AI 降低个体创业成本后，地方政府的场景开放政策能否把低成本 AI 一人创业转化为有真实需求支撑的生产性创业？**

核心不是证明“AI 让一人公司变多”，而是研究地方政府通过开放真实应用场景、发布需求清单、组织揭榜挂帅、提供首试首用或政府采购机会，是否能把 AI 微型创业从“低成本注册进入”推进到“真实场景落地”。

---

## 1. 理论框架

### 1.1 基本逻辑

AI 尤其是大模型、AI 编程工具、智能体工具，降低了个体创业的固定成本。过去需要多人组织完成的研发、运营、产品设计、内容生成和客户服务任务，现在可能由一个人或一个微型团队完成。因此，AI 可能推动企业组织边界收缩，表现为新注册 AI 企业更小、更轻、更一人化。

但低成本进入不等于生产性创业。大量 AI 一人企业可能只是实验性注册、政策套利、低质量进入或空壳公司。真正关键的问题是：这些低成本进入是否获得真实需求、首单机会、产品化路径和市场认证。

地方政府的“场景开放”正好对应这个缺口。场景开放不是一般补贴，而是需求侧创新政策。它通过场景清单、需求清单、揭榜挂帅、首试首用、供需对接和政府采购，把公共部门或产业部门中的真实 AI 应用需求释放给企业。

因此，本文关注的因果链条是：

```text
AI 降低创业固定成本
        ↓
AI 一人企业 / AI 微型企业进入增加
        ↓
地方政府场景开放降低需求不确定性
        ↓
获得首单、试点、中标、备案、软著、专利等真实转化
        ↓
低成本进入转化为生产性创业
```

### 1.2 核心贡献边际

本文不直接研究 GenAI 是否促进 solo founder 或小企业进入。这个泛化问题已经有非常接近的工作。本文的边际是：

1. 把中国地方政府的“场景开放”定义为可编码的需求侧政策工具；
2. 区分低成本进入与生产性转化；
3. 研究 AI 一人企业是否在场景开放后不仅注册增加，而且更可能获得真实需求落地；
4. 使用 GenAI 公告和 CAC 备案作为城市 AI readiness / 真实性验证，而不是作为主 treatment。

---

## 2. 核心研究问题与假设

### 2.1 主研究问题

地方政府开放 AI 应用场景，是否促进本地 AI 微型创业进入，并推动企业组织形态向一人公司 / 超级个体收缩？进一步，这种低成本进入是否能够转化为有真实需求支撑的生产性创业？

### 2.2 假设

**H1：场景开放促进本地 AI 企业进入。**  
发布 AI 场景清单、需求清单或揭榜挂帅项目后，城市新增 AI 企业数量上升。

**H2：场景开放提高新增 AI 企业中的一人企业占比。**  
场景开放后，新增 AI 企业中一人有限责任公司、股东数为 1、主要人员数较少的企业占比上升。

**H3：场景开放推动新增 AI 企业组织形态收缩。**  
场景开放后，新增 AI 企业的平均注册资本、股东数和主要人员数下降。

**H4：场景开放促进 AI 一人企业的生产性转化。**  
场景开放后注册的 AI 一人企业，更可能在后续获得政府采购中标、CAC 备案、软件著作权、AI 专利、增资、存续等真实经营结果。

**H5：上述效应在 AI readiness 更高、场景质量更高、产业匹配度更高的城市更强。**

---

## 3. 关键概念定义

### 3.1 场景开放

本文将“场景开放”定义为：

> 地方政府、公共部门、国有平台、开发区管委会或产业主管部门，将具体 AI 应用需求以场景清单、需求清单、揭榜挂帅、应用场景项目、首试首用、供需对接或采购机会等形式公开释放，并允许外部企业参与测试、试点、交付或中标的需求侧政策行为。

它不是单纯的“支持 AI 应用”口号，也不是一般性产业补贴。

### 3.2 可编码条件

城市 `c` 在月份 `t` 被定义为发生场景开放，至少要满足以下条件：

1. 有明确发布日期；
2. 发布主体为政府部门、公共机构、国有平台、开发区管委会或官方产业平台；
3. 文件或公告中出现以下至少一种形式：
   - 场景清单；
   - 应用场景开放；
   - 需求清单；
   - 揭榜挂帅；
   - 供需对接；
   - 首试首用；
   - 政府首单；
   - 公共部门开放场景；
4. 能识别具体场景数量、场景名称、需求方向、申报入口、责任单位、预算金额、申报截止日或中标结果中的至少一项；
5. 不是单纯的政策口号、新闻宣传或产业愿景表述。

### 3.3 不计入主 treatment 的政策

以下政策不单独算作场景开放：

- 单纯建设 OPC 社区；
- 单纯发放算力券；
- 单纯免租或提供办公空间；
- 单纯创业奖励；
- 单纯举办创业大赛；
- 泛泛的人工智能产业行动方案但无具体场景清单；
- 企业自己发布的产品应用案例；
- 媒体报道但没有官方文件、官方平台或项目清单支撑。

这些政策可以作为控制变量或竞争性政策变量。

### 3.4 场景开放分级

| 等级 | 定义 | 研究中使用方式 |
|---|---|---|
| 0 | 无 AI / OPC / 场景相关政策 | control |
| 1 | 有 AI / OPC / 算力券 / 社区 / 免租政策，但无明确场景清单 | 核心 control |
| 2 | 政策中提到开放应用场景，但无清单、数量、申报机制 | 弱 treatment，稳健性使用 |
| 3 | 发布明确场景清单、需求清单、揭榜挂帅项目，有项目名称或数量 | 主 treatment |
| 4 | 场景清单绑定预算、采购、中标、首试首用、示范项目或验收机制 | 高质量 treatment |

主回归建议使用等级 3 和等级 4 作为 treatment，等级 2 放入稳健性或扩展分析。

---

## 4. 样本设计

### 4.1 主样本

主样本单元：**城市 × 月份**。

推荐样本期：

```text
2023-01 至 2026-06
```

如果后续数据补齐，可以延长至：

```text
2023-01 至 2026-12
```

### 4.2 城市分组

| 组别 | 定义 | 用途 |
|---|---|---|
| A 组 | 有明确 AI 场景开放、场景清单、揭榜挂帅或需求清单的城市 | treated |
| B 组 | 有 AI / OPC / 算力券 / 社区政策，但没有明确场景开放的城市 | 核心 control |
| C 组 | 没有明显 AI / OPC / 场景政策的城市 | 辅助 control |

主回归优先使用 A 组 vs B 组。原因是 A 和 B 都暴露于 AI 热潮和地方产业政策冲动，区别主要在于 A 有“真实场景开放”。这样比 A 组 vs 普通城市更能隔离场景开放的边际效应。

### 4.3 Pilot 城市建议

第一轮 pilot 不做全国全量，先做 15–25 个 treated 城市及其匹配 control。

候选 treated 城市包括：

- 成都；
- 武汉；
- 深圳龙华；
- 合肥庐阳；
- 合肥高新区；
- 济南；
- 泉州丰泽；
- 北京；
- 东莞；
- 苏州；
- 杭州；
- 南京；
- 广州；
- 青岛；
- 宁波；
- 厦门。

每个 treated 城市匹配 2–3 个 control 城市，优先同省、邻省或 AI 基础相近城市。

---

## 5. 数据表设计

建议建立六张底表。

### 5.1 表 A：policy_event_city_month.csv

用途：记录 treatment 与相关政策。

| 字段 | 含义 |
|---|---|
| city | 城市 |
| province | 省份 |
| district | 区县，如果政策为区县级 |
| policy_title | 政策或公告标题 |
| policy_date | 发布日期 |
| policy_month | 发布月份 |
| policy_level | 市级 / 区县级 / 园区级 |
| issuer | 发布主体 |
| source_url | 来源链接 |
| source_type | 政府官网 / 公共资源平台 / 开发区官网 / 新闻稿 |
| scenario_open | 是否为场景开放政策 |
| scenario_level | 场景开放等级 0–4 |
| scenario_count | 场景数量 |
| scenario_budget | 总预算或支持金额 |
| scenario_verticals | 场景行业，如政务、制造、医疗、教育、文旅、交通 |
| has_application_channel | 是否有申报入口 |
| has_deadline | 是否有申报截止日 |
| has_procurement_link | 是否明确采购、中标、首试首用或政府首单 |
| has_result_disclosure | 是否公布入选或中标结果 |
| has_opc_policy | 是否同时有 OPC 政策 |
| has_compute_voucher | 是否有算力券 |
| has_model_voucher | 是否有模型券 / Token 券 |
| has_rent_subsidy | 是否有免租或空间补贴 |
| has_startup_reward | 是否有创业奖励 |
| notes | 人工核验备注 |

### 5.2 表 B：firm_registration_raw.csv

用途：企业注册微观数据。

| 字段 | 含义 |
|---|---|
| firm_id | 企业唯一 ID |
| firm_name | 企业名称 |
| province | 省份 |
| city | 城市 |
| district | 区县 |
| address | 注册地址 |
| establish_date | 成立日期 |
| establish_month | 成立月份 |
| industry_code | 行业代码 |
| business_scope | 经营范围 |
| enterprise_type | 企业类型 |
| registered_capital | 注册资本 |
| shareholder_count | 股东数 |
| natural_person_sole | 是否自然人独资 |
| legal_person_sole | 是否法人独资 |
| one_person_llc | 是否一人有限责任公司 |
| key_personnel_count | 主要人员数 |
| status | 存续 / 注销 / 吊销等 |
| data_source | 企查查 / 天眼查 / 启信宝 / NECIPS |

### 5.3 表 C：city_month_entry.csv

用途：城市×月企业进入结果。

| 字段 | 构造 |
|---|---|
| city | 城市 |
| month | 月份 |
| total_entry | 当月新注册企业数 |
| ai_entry_narrow | 窄口径 AI 新企业数 |
| ai_entry_medium | 中口径 AI 新企业数 |
| ai_entry_broad | 宽口径 AI 新企业数 |
| ai_entry_share | AI 新企业数 / 全部新企业数 |
| one_person_ai_entry | AI 一人有限责任公司数 |
| one_person_ai_share | AI 一人有限责任公司数 / AI 新企业数 |
| solo_shareholder_ai_entry | 股东数为 1 的 AI 新企业数 |
| micro_ai_entry | 股东数≤1 或主要人员数≤3 的 AI 新企业数 |
| avg_ai_capital | 新 AI 企业平均注册资本 |
| median_ai_capital | 新 AI 企业注册资本中位数 |
| avg_ai_shareholders | 新 AI 企业平均股东数 |
| avg_ai_key_personnel | 新 AI 企业平均主要人员数 |
| non_ai_entry | 非 AI 企业注册数 |
| traditional_entry | 传统行业企业注册数，用作 placebo |
| service_non_ai_entry | 非 AI 服务业注册数，用作 placebo |

### 5.4 表 D：productive_outcome_city_month.csv

用途：城市层面的生产性创业结果。

| 字段 | 数据源 | 含义 |
|---|---|---|
| city | - | 城市 |
| month | - | 月份 |
| ai_procure_win_count | 中国政府采购网 / 公共资源交易中心 | AI 项目中标数量 |
| ai_procure_win_amount | 同上 | AI 项目中标金额 |
| local_ai_win_count | 同上 + 企业注册地匹配 | 本地 AI 企业中标数 |
| solo_ai_win_count | 同上 + 企业类型匹配 | 一人 AI 企业中标数 |
| young_ai_win_count | 同上 + 成立时间匹配 | 成立 0–3 年 AI 企业中标数 |
| cac_new_filing | CAC | 新增 CAC 备案数 |
| genai_service_filing | CAC | 生成式服务备案数 |
| deep_synthesis_filing | CAC | 深度合成算法备案数 |
| algorithm_filing | CAC | 算法备案数 |
| software_copyright | 软著数据库 | AI 相关软著数量 |
| ai_patent_application | 专利数据库 | AI 专利申请数 |
| ai_patent_grant | 专利数据库 | AI 专利授权数 |

### 5.5 表 E：ai_base_city.csv

用途：城市政策前 AI readiness / 真实性基础。

| 字段 | 构造 |
|---|---|
| city | 城市 |
| pre_ai_firm_stock | 政策前 AI 企业存量 |
| pre_ai_patent_stock | 政策前 AI 专利存量 |
| pre_genai_announcement_count | 政策前本地上市公司 GenAI 公告数量 |
| pre_genai_announcement_intensity | 政策前 GenAI 公告强度 |
| pre_cac_count | 政策前 CAC 备案数量 |
| pre_genai_service_cac | 政策前生成式服务备案数量 |
| pre_deep_synthesis_cac | 政策前深度合成算法备案数量 |
| pre_algorithm_cac | 政策前算法备案数量 |
| announce_cac_match | 本地上市公司 GenAI 公告与 CAC 是否匹配 |
| pre_digital_economy_proxy | 政策前数字经济基础变量 |

注意：这些变量应固定在政策前，不能使用政策后的 CAC 或公告作为控制变量，避免 bad control。

### 5.6 表 F：firm_cohort_conversion.csv

用途：企业 cohort 层面的生产性转化。

| 字段 | 含义 |
|---|---|
| firm_id | 企业唯一 ID |
| city | 城市 |
| district | 区县 |
| cohort_month | 注册月份 |
| post_scenario_cohort | 是否注册在本市场景开放之后 |
| ai_firm | 是否 AI 企业 |
| ai_keyword_type | 窄 / 中 / 宽口径 |
| one_person_llc | 是否一人有限责任公司 |
| shareholder_count | 股东数 |
| key_personnel_count | 主要人员数 |
| registered_capital | 注册资本 |
| within_6m_procurement | 注册后 6 个月是否中标 |
| within_12m_procurement | 注册后 12 个月是否中标 |
| within_6m_cac | 注册后 6 个月是否 CAC 备案 |
| within_12m_cac | 注册后 12 个月是否 CAC 备案 |
| within_12m_software | 注册后 12 个月是否软著 |
| within_12m_patent | 注册后 12 个月是否专利 |
| survival_12m | 注册后 12 个月是否存续 |
| capital_increase_12m | 注册后 12 个月是否增资 |
| shareholder_increase_12m | 注册后 12 个月是否新增股东 |

---

## 6. AI 企业识别口径

### 6.1 窄口径

经营范围包含以下关键词之一：

```text
人工智能
大模型
生成式人工智能
智能体
AIGC
算法开发
深度学习
机器学习
自然语言处理
计算机视觉
```

### 6.2 中口径

窄口径 + 以下关键词：

```text
智能软件
智能系统
智能机器人
数据智能
智能算法
智能制造系统
智能控制
```

### 6.3 宽口径

中口径 + 以下关键词：

```text
软件开发
信息系统集成
互联网数据服务
数据处理
云计算
物联网技术
数字技术服务
```

主回归建议使用窄口径和中口径。宽口径只做稳健性，因为容易混入普通软件外包和信息服务企业。

---

## 7. 变量构造

### 7.1 主 treatment

二元处理变量：

```math
ScenarioOpen_{c,t}=1[t \geq FirstScenarioMonth_c]
```

其中 `FirstScenarioMonth_c` 为城市首次发布明确 AI 场景清单、需求清单、揭榜挂帅或首试首用项目的月份。

剂量变量：

```math
ScenarioDose_{c,t}=\log(1+ScenarioCount_{c,t})
```

累计剂量：

```math
CumScenarioDose_{c,t}=\log(1+\sum_{\tau \leq t}ScenarioCount_{c,\tau})
```

预算剂量：

```math
ScenarioBudget_{c,t}=\log(1+Budget_{c,t})
```

高质量场景变量：

```math
HighQualityScenario_{c,t}=1
```

当且仅当政策包含预算、责任单位、申报机制、中标公示或采购链接中的至少两项。

### 7.2 第一阶段结果：低成本进入

AI 企业进入：

```math
AIEntry_{c,t}=\log(1+\#NewAIFirms_{c,t})
```

AI 企业进入占比：

```math
AIEntryShare_{c,t}=\frac{\#NewAIFirms_{c,t}}{\#AllNewFirms_{c,t}}
```

AI 一人企业进入：

```math
SoloAIEntry_{c,t}=\log(1+\#NewAIOnePersonLLC_{c,t})
```

AI 一人企业占比：

```math
SoloAIShare_{c,t}=\frac{\#NewAIOnePersonLLC_{c,t}}{\#NewAIFirms_{c,t}}
```

组织形态收缩变量：

```math
AvgCapital_{c,t}
```

```math
AvgShareholderCount_{c,t}
```

```math
AvgKeyPersonnelCount_{c,t}
```

### 7.3 第二阶段结果：生产性转化

城市层面：

- AI 政府采购中标数量；
- AI 政府采购中标金额；
- 本地 AI 企业中标数；
- 一人 AI 企业中标数；
- 年轻 AI 企业中标数；
- CAC 新备案；
- AI 软著；
- AI 专利。

企业 cohort 层面：

```math
Conversion_{i}^{12m}=1
```

如果企业注册后 12 个月内出现以下任一结果：

- 政府采购中标；
- CAC 备案；
- AI 软件著作权；
- AI 专利；
- 增资；
- 存续；
- 新增股东或机构股东。

不建议主表一开始使用综合指数。主表先分别展示单项结果，综合指数可放稳健性。

---

## 8. 基准模型

### 8.1 城市×月 DID

主模型：

```math
Y_{c,t}=\beta ScenarioOpen_{c,t}+\mu_c+\lambda_t+X_{c,t}+\epsilon_{c,t}
```

更强版本：

```math
Y_{c,t}=\beta ScenarioOpen_{c,t}+\mu_c+\lambda_{p,t}+X_{c,t}+\epsilon_{c,t}
```

其中：

- `c` 表示城市；
- `t` 表示月份；
- `p` 表示省份；
- `μ_c` 为城市固定效应；
- `λ_t` 为月份固定效应；
- `λ_{p,t}` 为省份 × 月份固定效应；
- `X_{c,t}` 为城市时间变化控制变量。

正式主表建议优先使用：

```text
城市固定效应 + 省份 × 月份固定效应
```

这样相当于在同省同月内比较场景开放城市与未开放城市。

### 8.2 估计方法

| 结果变量类型 | 推荐估计 |
|---|---|
| count，如企业数、中标数 | PPML；或 log(1+y) OLS |
| share，如一人企业占比 | OLS；必要时 fractional logit |
| amount，如中标金额、注册资本 | log(1+y) OLS |
| firm-level binary outcome | LPM；稳健性用 logit / probit |

标准误：

- 基准：城市层面聚类；
- 城市数量较少时：wild cluster bootstrap；
- 如果月份共同冲击强：城市和月份双向聚类作为稳健性。

---

## 9. 事件研究

事件研究模型：

```math
Y_{c,t}=\sum_{k=-K,k\neq -1}^{L}\beta_k 1[t-FirstScenarioMonth_c=k]+\mu_c+\lambda_{p,t}+X_{c,t}+\epsilon_{c,t}
```

建议窗口：

```text
k = -12 到 +12
```

如果 post 期不足，先用：

```text
k = -9 到 +6
```

重点检查：

1. 政策前系数不能系统性上升；
2. AIEntry 在政策后 1–3 个月是否上升；
3. SoloAIShare 在政策后是否上升；
4. 采购中标、CAC 等 productive outcome 是否在政策后 3–6 个月出现变化；
5. 非 AI 企业进入不应同步跳跃。

正式版本不要只依赖 TWFE event study。建议报告：

- TWFE event study；
- Sun-Abraham event study；
- Callaway-Sant'Anna DID；
- stacked DID。

---

## 10. 生产性转化模型

### 10.1 城市层面转化

```math
ProductiveY_{c,t+k}=\beta ScenarioOpen_{c,t}+\mu_c+\lambda_{p,t}+X_{c,t}+\epsilon_{c,t}
```

其中 `ProductiveY` 包括：

- AI procurement wins；
- AI procurement amount；
- local young AI winner count；
- solo AI winner count；
- CAC new filings；
- AI software copyright；
- AI patent application / grant。

建议滞后窗口：

```text
k = 1, 3, 6, 12 months
```

### 10.2 企业 cohort 层面转化

样本限定为新注册 AI 企业。

```math
Conversion_{i,c,m}^{12m}=\beta PostScenarioCohort_{i,c,m}+\theta OnePersonLLC_i+\delta PostScenarioCohort_{i,c,m}\times OnePersonLLC_i+\mu_c+\lambda_m+Z_i+\epsilon_i
```

其中：

- `Conversion_{i,c,m}^{12m}` 为企业注册后 12 个月内是否出现采购中标、CAC、软著、专利、增资或存续；
- `PostScenarioCohort` 表示企业是否注册在本市场景开放之后；
- `OnePersonLLC` 表示是否一人有限责任公司；
- `δ` 是关键系数，表示场景开放是否尤其提升一人 AI 企业的生产性转化。

更简洁版本：

```math
Conversion_{i,c,m}^{12m}=\beta TreatCityPost_{c,m}+\mu_c+\lambda_m+Industry_i+Z_i+\epsilon_i
```

其中 `Z_i` 包括注册资本、企业类型、股东数、主要人员数、AI 关键词强度等。

---

## 11. GenAI 公告与 CAC 的使用方式

### 11.1 不作为主 treatment

GenAI 公告是企业自愿文本，容易与企业战略选择、地方宣传、资本市场预期和产业基础混在一起。CAC 备案更适合作为产品化、合规化和真实性验证。两者都不建议作为主 treatment。

### 11.2 作为政策前 AI readiness

构造城市层面的政策前 AI readiness：

```math
AIBase_{c,pre}
```

包括：

- 政策前本地上市公司 GenAI 公告数量；
- 政策前 GenAI 公告文本强度；
- 政策前 CAC 备案数量；
- 政策前生成式服务备案数量；
- 政策前深度合成算法备案数量；
- 政策前算法备案数量；
- 本地公告企业是否与 CAC 企业匹配；
- 政策前 AI 企业存量；
- 政策前 AI 专利存量。

### 11.3 异质性模型

```math
Y_{c,t}=\beta_1 ScenarioOpen_{c,t}+\beta_2 ScenarioOpen_{c,t}\times AIBase_{c,pre}+\mu_c+\lambda_{p,t}+X_{c,t}+\epsilon_{c,t}
```

因为 `AIBase_{c,pre}` 是城市固定变量，其主效应会被城市固定效应吸收。重点看交互项。

预期：

```math
\beta_2 > 0
```

解释：场景开放更能激活已有 AI 能力的城市；没有 AI 基础的地方，即使发布场景清单，也可能只是政策模仿或政策空转。

### 11.4 CAC 作为 construct validity

```math
CACNewFiling_{c,t+k}=\beta ScenarioOpen_{c,t}+\mu_c+\lambda_{p,t}+X_{c,t}+\epsilon_{c,t}
```

如果场景开放后 CAC 新备案增加，说明政策不仅带来注册进入，也带来产品合规化和真实应用服务。

---

## 12. 识别威胁与应对

### 12.1 先发城市本来 AI 基础更强

应对：

1. 城市固定效应；
2. 省份 × 月份固定效应；
3. 控制政策前 AI 企业存量、AI 专利、CAC、GenAI 公告；
4. A 组 vs B 组，即场景开放城市 vs 只有 OPC / AI 支持但无场景开放的城市；
5. 匹配样本：按 2023 年 GDP、人口、AI 企业存量、专利存量、数字经济基础匹配。

### 12.2 政策追逐创业热潮

应对：

1. event study 检查政策前趋势；
2. 加入政策 lead terms；
3. 去掉政策前 1–2 个月，避免政策预热；
4. 使用政策正式发布日期，而不是媒体预热日期；
5. placebo：将政策日期提前 6 或 12 个月。

如果政策前 AIEntry 已经明显上升，主设计应降级或改为“政策供给 / 政策扩散”研究。

### 12.3 场景开放与其他 OPC 政策同时出现

应对：

同时控制：

```math
OPCCommunity_{c,t}, ComputeVoucher_{c,t}, RentSubsidy_{c,t}, StartupReward_{c,t}
```

或者只比较：

```text
有 OPC 政策且有场景开放的城市
vs
有 OPC 政策但无场景开放的城市
```

### 12.4 一人公司增加可能只是空壳注册

这是最重要的实质威胁。

应对：检验 productive conversion。

- 是否获得政府采购中标；
- 是否 CAC 备案；
- 是否软著；
- 是否 AI 专利；
- 是否存续；
- 是否增资；
- 是否招聘或新增股东。

如果只看到注册上升，看不到任何 productive outcome，论文结论应改为：

> 场景开放促进了低成本 AI 进入，但未能显著提高生产性转化。

这仍然有价值，但论文定位会从“生产性创业”转为“政策诱导实验性进入”。

### 12.5 场景开放只是政策口号

应对：构造场景质量变量。

| 质量指标 | 含义 |
|---|---|
| scenario_count | 场景数量 |
| budget_available | 是否有预算 |
| procurement_linked | 是否明确采购、揭榜、中标或首单 |
| department_named | 是否明确责任部门 |
| deadline_named | 是否有申报截止日 |
| firm_eligibility | 是否明确企业资格 |
| result_disclosure | 是否公布入选、中标或落地结果 |

高质量场景政策应比低质量口号型政策更有效。

---

## 13. 稳健性检验

### 13.1 替换 AI 企业口径

- 窄口径 AI 关键词；
- 中口径 AI 关键词；
- 宽口径 AI 关键词；
- 去掉“智能”泛词；
- 去掉普通软件开发类企业；
- 只保留含“大模型 / AIGC / 智能体 / 生成式 AI”的企业。

### 13.2 替换一人企业口径

- 企业类型 = 一人有限责任公司；
- 股东数 = 1；
- 自然人独资；
- 股东数 = 1 且主要人员数 ≤ 3；
- 注册资本低于城市-行业中位数的小型 AI 企业。

### 13.3 替换 treatment 口径

- 首次场景清单日期；
- 首次揭榜挂帅日期；
- 首次有预算场景日期；
- 首次 procurement-linked 场景日期；
- 场景数量剂量；
- 预算金额剂量；
- 高质量场景数量剂量。

### 13.4 Placebo outcomes

以下结果理论上不应显著：

- 非 AI 企业进入；
- 传统制造企业进入；
- 餐饮 / 零售企业进入；
- 非 AI 一人有限责任公司占比；
- 政策前 CAC 备案；
- 政策前采购中标。

### 13.5 Placebo treatment

- 随机打乱政策城市；
- 政策日期提前 6 个月；
- 政策日期提前 12 个月；
- 使用普通 AI 新闻发布会日期；
- 使用非场景类 AI 政策日期。

### 13.6 样本稳健性

- 排除北上广深杭；
- 排除省会城市；
- 只保留同省 matched control；
- 只保留有 OPC / AI 政策城市；
- 只保留政策前已有 AI 企业存量的城市；
- 排除政策密集月份；
- 逐个排除成都、深圳、武汉、杭州等超级 treated 城市。

---

## 14. 异质性分析

### 14.1 AI readiness

```math
ScenarioOpen_{c,t} \times AIBase_{c,pre}
```

AIBase 可由 pre-CAC、pre-GenAI announcement、pre-AI patent、pre-AI firm stock 构造。

预期：AI 基础越强，场景开放效果越强。

### 14.2 场景质量

```math
ScenarioOpen_{c,t} \times HighQualityScenario_c
```

预期：有预算、有申报、有采购链接、有结果披露的高质量场景更有效。

### 14.3 政府能力

```math
ScenarioOpen_{c,t} \times GovCapacity_c
```

GovCapacity 可包括：

- 财政自给率；
- 营商环境；
- 数字政府指数；
- 政府采购透明度；
- 公共资源交易平台活跃度。

预期：政府能力强的地方，场景开放更容易转化为真实订单。

### 14.4 产业匹配

```math
ScenarioOpen_{c,t} \times IndustrialFit_c
```

可构造：

```math
Fit_c = \sum_s ScenarioShare_{c,s} \times PreAIFirmShare_{c,s}
```

其中 `s` 表示应用垂直领域，如政务、制造、医疗、教育、交通、文旅。

预期：场景需求和本地 AI 能力匹配度越高，效果越强。

---

## 15. 表格安排

### Table 1：政策事件和样本描述

内容：

- treated 城市数量；
- control 城市数量；
- 政策月份分布；
- 场景数量分布；
- 场景类型分布；
- treated vs control 的政策前平衡性。

### Table 2：AI 创业进入

Y：

- log(1 + AIEntry)；
- AIEntryShare；
- log(1 + SoloAIEntry)；
- SoloAIShare。

X：

- ScenarioOpen；
- ScenarioDose。

FE：

- city FE；
- month FE；
- province × month FE。

### Table 3：组织形态收缩

Y：

- avg registered capital；
- median registered capital；
- avg shareholder count；
- avg key personnel count；
- share of shareholder_count = 1；
- share of key_personnel_count ≤ 3。

### Table 4：Event study

图 + 表。

Y：

- AIEntry；
- SoloAIShare；
- AI procurement wins；
- non-AI entry placebo。

### Table 5：城市层面生产性转化

Y：

- AI procurement wins；
- AI procurement amount；
- local young AI winner count；
- solo AI winner count；
- CAC new filings；
- software copyright；
- AI patents。

### Table 6：企业 cohort 层面生产性转化

样本：新注册 AI 企业。

Y：

- within_12m_procurement；
- within_12m_CAC；
- within_12m_software；
- within_12m_patent；
- survival_12m；
- capital_increase_12m。

核心 X：

- post-scenario cohort；
- post-scenario cohort × one-person LLC。

### Table 7：异质性

- pre-CAC high vs low；
- pre-GenAI announcement high vs low；
- high-quality scenario vs low-quality scenario；
- high industrial fit vs low fit。

### Table 8：Placebo / robustness

- 非 AI 企业；
- 传统行业；
- 假政策日期；
- 替换 AI 关键词；
- 替换 treatment；
- A vs B sample only；
- 排除头部城市。

---

## 16. 最小可行 Pilot

### 16.1 Pilot 目标

不是证明最终结论，而是判断这条线是否值得继续投入。

### 16.2 Pilot 数据范围

```text
样本：15–25 个场景开放城市 + 每个城市 2–3 个 control
时间：2023-01 至 2026-06
频率：城市 × 月
```

### 16.3 Pilot 必备数据

| 文件 | 必备字段 |
|---|---|
| policy_event_city_month.csv | city, policy_month, scenario_open, scenario_count, scenario_level |
| city_month_entry.csv | city, month, ai_entry, one_person_ai_entry, ai_entry_share, one_person_ai_share, non_ai_entry |
| productive_outcome_city_month.csv | city, month, ai_procure_win_count, ai_procure_win_amount, cac_new_filing |
| ai_base_city.csv | city, pre_ai_firm_stock, pre_genai_announcement_count, pre_cac_count |

### 16.4 Pilot 只跑四个结果

1. AIEntry；
2. SoloAIShare；
3. AI procurement wins；
4. non-AI entry placebo。

### 16.5 Pilot 四张图

1. Treated vs control 的 AIEntry raw trend；
2. AIEntry 的 event study；
3. SoloAIShare 的 event study；
4. non-AI entry 的 placebo event study。

### 16.6 Go / No-go 标准

| 检查 | 通过标准 |
|---|---|
| treated 数量 | 至少 15 个明确场景开放城市 |
| 政策时点 | 不能全部挤在同一个月 |
| pretrend | AIEntry 和 SoloAIShare 政策前不能明显上升 |
| 主结果 | AIEntry 或 SoloAIShare 至少一个方向为正 |
| 生产性结果 | procurement 或 CAC 至少一个方向为正 |
| placebo | non-AI entry 不应显著跳跃 |
| control 质量 | A vs B 样本中结果不能完全消失 |

### 16.7 可能结果解释

| Pilot 结果 | 解释 | 后续策略 |
|---|---|---|
| AIEntry 正向，SoloAIShare 正向，procurement/CAC 正向 | 最强结果：场景开放促进一人 AI 创业和生产性转化 | 继续全国扩展 |
| AIEntry 正向，SoloAIShare 不显著 | 场景开放促进 AI 创业，但一人企业机制弱 | 改成 AI 微型创业，不强调一人公司 |
| AIEntry 正向，procurement/CAC 不动 | 低成本进入，但未生产性转化 | 改成政策诱导实验性进入 / 空转风险 |
| pretrend 崩 | 因果设计危险 | 改做政策供给 / 政策扩散研究 |
| placebo 也显著 | 可能是全行业创业热潮 | 收窄 AI 口径或更换 control |
| A vs B 消失 | 场景开放边际弱，可能只是 OPC 政策包效果 | 改做 OPC 综合政策或场景质量异质性 |

---

## 17. 本地实现步骤

### Step 1：政策事件表

1. 从已有 OPC / 场景政策材料中抽取政策；
2. 标记是否为场景开放；
3. 编码场景等级 0–4；
4. 记录政策日期、数量、预算、链接；
5. 手工核验前 20 个 treated 城市。

### Step 2：企业注册数据

1. 从企查查 / 天眼查 / 启信宝 / NECIPS 获取新注册企业；
2. 保留成立日期、企业类型、经营范围、注册资本、股东数、主要人员数、地址；
3. 用关键词识别 AI 企业；
4. 聚合到城市×月。

### Step 3：生产性结果

1. 从中国政府采购网和地方公共资源交易中心爬取 AI 相关中标；
2. 通过企业名称匹配到注册数据；
3. 标记本地企业、一人企业、年轻企业中标；
4. 合并 CAC 备案、软著、专利。

### Step 4：AI readiness

1. 使用既有 GenAI 公告数据，按上市公司所在地聚合到城市；
2. 使用 CAC 备案数据，按企业所在地聚合到城市；
3. 固定在政策前；
4. 构造高低组或标准化指数。

### Step 5：试跑模型

先跑：

```text
TWFE baseline
Event study
A vs B restricted sample
Placebo non-AI entry
```

再跑：

```text
CSDID
stacked DID
heterogeneity by AI readiness
productive conversion
```

---

## 18. 论文中文题目备选

最推荐：

> 从低成本进入到生产性创业：地方政府场景开放与 AI 一人企业成长

其他备选：

1. 场景开放能否促进 AI 超级个体创业？来自地方政府应用场景清单的证据
2. 需求侧创新政策与 AI 微型创业：基于地方政府场景开放的经验证据
3. 地方政府场景开放、AI 一人企业与生产性创业
4. 政府作为第一客户：场景开放与 AI 微型企业成长
5. 应用场景开放与 AI 创业进入：来自中国城市的证据

---

## 19. 当前最重要的判断

当前版本的实验设计应固定为：

```text
主 X：AI 场景开放，而不是 GenAI 公告 / CAC。
主 Y：AI 企业进入、一人有限责任公司占比、组织形态收缩。
核心经济效益 Y：AI 采购中标、CAC、软著、专利。
关键补充设计：新注册 AI 企业 cohort 的 productive conversion。
GenAI 公告和 CAC：pre-treatment AI readiness / construct validity，不做主 treatment。
```

这套设计的优势是，它不再和已有研究争夺“AI 是否让一人创业增加”的泛化结论，而是研究中国地方政府开放真实需求场景后，能否把 AI 一人创业从低成本注册推进到生产性创业。

---

## 20. 待核验清单

下一步必须核验：

1. 能否收集到至少 15 个明确场景开放城市；
2. 政策时点是否有足够错位，而不是集中在同一月份；
3. 企业注册数据能否稳定识别：一人有限责任公司、股东数、主要人员数、经营范围；
4. AI 企业关键词是否过宽或过窄；
5. 政府采购 AI 中标数据能否匹配到企业注册主体；
6. CAC 备案能否稳定匹配城市；
7. treated vs control 的政策前 AIEntry 是否平行；
8. 场景开放是否和其他 OPC 政策高度同月共现；
9. A vs B control 组结果是否仍存在；
10. 是否存在明显政策前创业热潮导致 reverse causality。

如果第 1–4 项不通过，题目需要重新定义变量。  
如果第 5–6 项不通过，论文只能写创业进入，不能强写生产性转化。  
如果第 7–9 项不通过，因果识别要降级，可能转向政策扩散或描述性制度研究。

