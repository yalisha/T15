# T15 场景开放实验设计 v0.3：重点区域版

日期：2026-06-23  
版本定位：在 v0.2 基础上，进一步落实“可不做全国全量，先做重点区域深度样本”的实验设计。  
当前题目暂定：

> **场景开放、AI 微型创业与真实需求响应：来自中国重点区域的经验证据**

或更理论化：

> **从低成本进入到真实需求响应：地方政府场景开放与 AI 微型创业**

---

## 0. v0.3 的核心变化

相对 v0.2，本版有四个调整：

1. **不强制全国全量。**  
   第一篇 2026 可发版采用“全国轻量政策库 + 重点区域深度面板”的策略。

2. **主样本从全国城市×月改为重点区域城市/区县×月。**  
   区县 / 园区级场景政策不再粗暴上推到城市层面，而是尽量在区县×月或园区所在区县×月识别。

3. **明确数据需求优先级。**  
   2026 版成败主要依赖：政策事件表、企业注册表、城市/区县级 AI 采购中标表、共同支撑协变量表。

4. **机制和异质性去小 cell 化。**  
   不把 “AI 一人企业中标” 和 “微型企业 CAC” 作为主机制；2026 版核心机制改为城市/区县级真实需求响应，即 AI 采购中标数量与金额。

---

## 1. 当前研究故事

AI 大模型、AI 编程和智能体工具降低了个体创业的供给侧成本，使一人或微型团队具备完成产品开发、内容生成、运营交付和客户服务等任务的能力。因此，AI 微型企业和一人企业可能快速进入。

但是，低成本进入不等于高质量创业。大量 AI 企业注册可能只是实验性进入、政策套利或空壳注册。真正约束 AI 微型创业的，不一定是“能否注册公司”，而是“是否有真实客户、真实场景和首单机会”。

地方政府的“场景开放”正好是一个需求侧政策工具。政府通过场景清单、需求清单、揭榜挂帅、首试首用、供需对接等方式，将公共部门或产业部门的真实 AI 应用需求项目化、清单化、可申报化，可能为 AI 微型创业提供首单机会和市场认证。

因此，本文的核心问题是：

> 当 AI 降低个体创业成本后，地方政府场景开放能否为 AI 微型创业提供真实需求支撑，并推动其从低成本进入走向真实需求响应？

2026 版不直接声称已经完整证明 firm-level productive conversion，而是更稳地检验：

\[
ScenarioOpen \rightarrow AIEntry / SoloAIEntry \rightarrow CityLevelDemandResponse
\]

2027 完整版再检验：

\[
ScenarioOpen \rightarrow AI Solo Entry \rightarrow FirmLevelProductiveConversion
\]

---

## 2. 研究版本划分

### 2.1 2026 可发版

2026 可发版的目标是形成一篇可投稿中文期刊的实证论文。

核心结果：

| 层级 | 变量 | 角色 |
|---|---|---|
| 第一阶段 | AI 企业进入、一人企业进入、一人企业占比、注册资本、股东数 | first stage / setting result |
| 真实需求响应 | 城市/区县级 AI 采购中标数量、AI 采购中标金额 | headline outcome |
| 早期质量迹象 | 增资、股东新增、经营范围扩展、短窗存续 | supporting evidence |
| 构念验证 | CAC 新备案、软著、专利 | robustness / construct validity |

2026 版的主结论应谨慎表述为：

> 场景开放不仅诱导 AI 微型创业进入，而且与城市/区县层面更强的 AI 真实需求响应相关。

不应过度写成：

> 场景开放已经把 AI 一人企业完整转化为生产性创业。

后者需要 2027 版 firm-level 12 个月窗口支撑。

### 2.2 2027 完整版

2027 完整版追踪政策后注册企业的 12 个月 / 18 个月表现。

核心 firm-level outcomes：

- 注册后 12 个月内是否获得政府采购中标；
- 注册后 12 个月内是否 CAC 备案；
- 注册后 12 个月内是否取得软件著作权；
- 注册后 12 个月内是否申请或授权 AI 专利；
- 12 / 18 个月存续；
- 增资；
- 新增股东；
- 招聘扩张；
- 入驻 OPC 社区；
- 获得算力券 / 模型券 / 场景券。

---

## 3. 样本策略：全国轻量库 + 重点区域深度库

### 3.1 为什么不强制全国全量

全国全量的优点是外部有效性强，但现实问题是：

1. 场景政策分散在地方政府门户、局委网站、园区网站、公众号和新闻稿中；
2. 政策层级混杂，既有城市级，也有区县级、园区级；
3. 全国铺开会导致政策编码粗糙，容易把口号式 AI 政策误判为场景开放；
4. 区县/园区级 treatment 上推到城市层面会稀释效应；
5. 采购中标、企业注册变更等机制数据需要细粒度核验，全国一次性铺开成本过高。

因此，v0.3 推荐：

> 全国轻量政策库用于描述扩散与样本代表性；重点区域深度库用于主回归。

### 3.2 全国轻量政策库

用途：

- 说明“场景开放”不是个别城市现象；
- 描述全国政策扩散；
- 避免被质疑只挑结果好看的地区；
- 为后续扩样提供政策事件池。

字段要求较低：

| 字段 | 要求 |
|---|---|
| 省份 / 城市 / 区县 | 必需 |
| 政策标题 | 必需 |
| 发布日期 | 必需 |
| 政策层级 | 必需 |
| 是否场景开放 | 必需 |
| scenario_grade | 必需 |
| source_url | 必需 |
| 场景数量 / 预算 / 采购链接 | 能拿则拿 |

### 3.3 重点区域深度库

用途：

- 主 DID / event study；
- 场景质量异质性；
- AI readiness 异质性；
- 机制：城市/区县级 AI 采购中标；
- 早期企业质量：增资、股东变更、短窗存续。

第一轮重点区域建议：

| 区域 | treated 候选 | control 候选 | 理由 |
|---|---|---|---|
| 广东 | 深圳龙华、东莞、广州部分区 | 佛山、惠州、中山、珠海部分区 | AI、制造业、政采活跃，区县政策丰富 |
| 长三角 | 上海徐汇、苏州工业园、南京、无锡、杭州、宁波、绍兴 | 常州、南通、镇江、嘉兴、湖州等 | 政策早、数字经济强，适合 AI readiness |
| 安徽 | 合肥庐阳、合肥高新区 | 芜湖、马鞍山、蚌埠等 | 合肥场景明确，省内 control 可找 |
| 湖北 / 四川 / 成渝 | 武汉、成都、重庆部分区 | 襄阳、宜昌、绵阳、德阳等 | 中西部样本，政策叙事强 |
| 补充 | 山东、福建 | 济南、青岛、泉州丰泽、厦门、福州等 | 若 treated 不足，用于补样本 |

### 3.4 样本规模底线

第一轮主样本最低要求：

| 项目 | 最低要求 |
|---|---:|
| 有效场景开放事件 | 15–25 个 |
| treated 地区 | 10 个以上 |
| control 地区 | treated 的 2 倍以上 |
| pre-period | 至少 18–24 个月 |
| post-period | 至少 3–9 个月 |
| AI 采购中标 | 城市/区县聚合后不能几乎全为 0 |
| 政策来源 | 主样本以官方或准官方来源为主 |

---

## 4. Treatment：场景开放定义与编码

### 4.1 操作化定义

场景开放是指：

> 地方政府、公共部门、国企平台、开发区管委会或官方产业平台，将具体 AI 应用需求以场景清单、需求清单、揭榜挂帅、应用场景项目、首试首用、供需对接等形式公开释放，并允许外部企业参与测试、试点、交付、申报或中标。

### 4.2 scenario_grade

| scenario_grade | 定义 | 用法 |
|---:|---|---|
| 0 | 无 AI / OPC / 场景相关政策 | 普通 control |
| 1 | 有 AI / OPC / 算力券 / 社区 / 免租等政策，但无明确场景开放 | 核心 control |
| 2 | 提到“开放场景”等表述，但无清单、数量、项目名称或申报机制 | 弱 treatment / robustness |
| 3 | 有明确场景清单、需求清单、揭榜挂帅项目或应用场景项目 | 主 treatment |
| 4 | 场景清单绑定预算、采购、中标、首试首用或结果公示 | 高质量 treatment |

主 treatment：

\[
ScenarioOpen_{r,t}=1[scenario\_grade_{r,t}\geq 3]
\]

高质量 treatment：

\[
HighQualityScenario_{r,t}=1[scenario\_grade_{r,t}=4]
\]

剂量 treatment：

\[
ScenarioDose_{r,t}=\log(1+\#Scenario_{r,t})
\]

质量分：

\[
QualityScore_{r,t}=\sum_j QualityComponent_{j,r,t}
\]

质量组件包括：

- 有具体场景名称；
- 有场景数量；
- 有预算；
- 有申报入口；
- 有申报截止日期；
- 有采购 / 首单 / 揭榜 / 中标机制；
- 有责任单位；
- 有结果公示。

---

## 5. 处理层级：城市、区县、园区不能混用

单位 \(r\) 可以是城市，也可以是区县或园区所在区县。处理层级必须与政策层级匹配。

| 政策层级 | 处理单元 | 说明 |
|---|---|---|
| 市级政策 | 城市×月 | 可进入城市面板 |
| 区县级政策 | 区县×月 | 不应直接上推为全市 treated |
| 园区级政策 | 园区×月；若企业地址无法到园区，则用所在区县×月 | 需标记可能稀释 |
| 省级政策 | 不作为主 treatment | 作为省份×月份 FE 或背景变量 |

若只能拿到城市级企业注册数据，而政策是区县级，则必须标记：

```text
city_level_imputed_treatment = 1
imputation_warning = 1
```

城市级归并版本可做 robustness，但主识别应优先使用区县层级。

---

## 6. 必需数据

### 6.1 政策事件表

文件建议：`policy_event_clean.csv`

单位：政策事件。

核心字段：

| 字段 | 说明 |
|---|---|
| event_id | 政策事件 ID |
| province | 省份 |
| city | 城市 |
| district | 区县 |
| park | 园区 |
| policy_level | city / district / park |
| policy_title | 政策标题 |
| policy_date | 政策发布日期 |
| policy_month | 政策月份 |
| source_url | 来源 |
| source_confidence | A/B/C/D |
| scenario_grade | 0–4 |
| scenario_open | scenario_grade >= 3 |
| high_quality_scenario | scenario_grade == 4 |
| scenario_count | 场景数量 |
| scenario_budget | 预算 |
| procurement_linked | 是否采购 / 首单 / 中标 linked |
| application_deadline | 是否有 deadline |
| responsible_department | 是否有责任单位 |
| result_disclosure | 是否有结果公示 |
| has_opc_policy | 是否有 OPC / 超级个体政策 |
| has_opc_community | 是否有 OPC 社区 |
| has_compute_voucher | 是否有算力券 |
| has_rent_subsidy | 是否免租 |
| has_startup_reward | 是否创业奖励 |

### 6.2 企业注册微观表

文件建议：`firm_registration_raw.csv`

单位：企业。

核心字段：

| 字段 | 说明 |
|---|---|
| firm_id | 企业唯一标识 |
| firm_name | 企业名 |
| establish_date / establish_month | 成立日期 / 月份 |
| province / city / district | 注册地 |
| address | 注册地址 |
| business_scope | 经营范围 |
| enterprise_type | 企业类型 |
| one_person_llc | 是否一人有限责任公司 |
| shareholder_count | 股东数 |
| registered_capital | 注册资本 |
| key_personnel_count | 主要人员数，若可得 |
| legal_status | 存续 / 注销 / 吊销 |
| capital_change_date | 增资日期 |
| shareholder_change_date | 股东变更日期 |
| scope_change_date | 经营范围变更日期 |

从该表聚合出：

| 变量 | 含义 |
|---|---|
| AIEntry | 当月新增 AI 企业数 |
| SoloAIEntry | 当月新增 AI 一人企业数 |
| SoloAIShare | 新增 AI 企业中一人企业占比 |
| AvgCapital | 新增 AI 企业平均注册资本 |
| AvgShareholderCount | 新增 AI 企业平均股东数 |
| NonAIEntry | 非 AI 企业进入 |
| TraditionalEntry | 传统行业企业进入 |

### 6.3 AI 采购中标表

文件建议：`ai_procurement_city_month.csv`

单位：采购项目；后续聚合为城市/区县×月。

字段：

| 字段 | 说明 |
|---|---|
| tender_id | 项目 ID |
| announcement_date | 中标公告日期 |
| announcement_month | 中标月份 |
| buyer_name | 采购方 |
| buyer_province / city / district | 采购方地区 |
| project_title | 项目标题 |
| project_description | 项目描述 |
| amount | 中标金额 |
| winner_name | 中标方 |
| winner_city | 中标方注册地，能匹配则填 |
| ai_project | 是否 AI 项目 |
| ai_project_type | 大模型 / 智能体 / 算法 / 政务 AI / 医疗 AI 等 |
| scenario_related | 是否能匹配到场景清单 |
| source_url | 来源 |

2026 主 outcome：

\[
AIProcurementWins_{r,t}
\]

\[
AIProcurementAmount_{r,t}
\]

注意：2026 主线不要求 firm-level winner 匹配到一人企业。若能匹配，可作为机制补充。

### 6.4 共同支撑协变量表

文件建议：`region_pre_covariates.csv`

单位：城市 / 区县，政策前固定。

字段：

| 变量 | 说明 |
|---|---|
| PreAIFirmStock | 政策前 AI 企业存量 |
| PreSoloAIFirmStock | 政策前 AI 一人企业存量 |
| PreAIPatentStock | 政策前 AI 专利 |
| PreCAC | 政策前 CAC 备案 |
| PreGenAIAnnouncement | 政策前上市公司 GenAI 公告 |
| GDP | GDP |
| Population | 人口 |
| FiscalSelfSufficiency | 财政自给率 |
| GovProcurementScale | 政府采购规模 |
| PreAIProcurement | 政策前 AI 采购中标 |
| DigitalEconomyIndex | 数字经济基础，若可得 |
| UniversityTalent | 高校 / 人才基础，若可得 |
| VCIncubator | VC / 孵化器基础，若可得 |

该表用于：

1. A/B 共同支撑检验；
2. AI readiness 异质性；
3. 匹配样本；
4. pre-period balance 表。

---

## 7. 增强数据

### 7.1 CAC

定位：construct validity / robustness，不作为 2026 主 outcome，不作为主 X。

用法：

| 变量 | 用途 |
|---|---|
| PreCAC | AI readiness |
| CACNewFiling | 真实性 / 合规化验证 |
| CACType | 生成式服务、深度合成算法、算法备案 |
| FirmMatchedCAC | 2027 firm-level conversion |

注意：CAC 对一人企业和微型企业的适用性可能有限，尤其生成式服务备案更偏平台型、大企业或有面向公众服务的主体。

### 7.2 软著 / 专利

定位：supporting evidence / robustness。

| 数据 | 用途 |
|---|---|
| AI 软件著作权 | 产品化迹象 |
| AI 专利申请 | 技术创新迹象 |
| AI 专利授权 | 滞后更长，稳健性 |
| 企业名匹配 | 2027 firm-level conversion |

### 7.3 企业变更

定位：2026 可观测的早期质量迹象。

优先级：

1. 增资；
2. 新增股东；
3. 经营范围扩展；
4. 地址变更 / 迁入园区；
5. 分支机构；
6. 短窗存续。

短窗存续不宜单独作为强证据，因为 6–12 个月内注销率可能天然较低。

---

## 8. 前置 pilot 闸门

### 闸 1：cell 大小先验

在大规模企业匹配前，先抽取 50–100 条 AI 政府采购中标公告，编码中标方：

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
| project_ai_type | 项目类型 |

决策规则：

- 若成立 0–3 年企业占比足够，则保留 young-firm procurement 机制；
- 若一人企业中标为个位数，则 `solo_ai_win_count` 不进主表；
- 若微型企业 CAC 为个位数，则 CAC 降为 construct validity；
- 2026 主 outcome 固定为城市/区县级 AI 中标数量与金额。

### 闸 2：A/B 共同支撑检验

A 组：有明确场景开放政策的地区。  
B 组：有 AI / OPC / 算力券 / 社区政策，但没有明确场景开放的地区。

需要比较政策前：

- AI 企业存量；
- AI 一人企业存量；
- AI 专利；
- GDP；
- 人口；
- 财政自给率；
- 政府采购规模；
- 政策前 AI 采购；
- PreCAC；
- PreGenAIAnnouncement。

决策规则：

- 若 A/B 共同支撑良好，主识别使用 A-vs-B DID；
- 若 B 组系统性偏弱、重叠不足，则主识别降级为 within-treated dose × quality；
- A-vs-B 作为描述性或 robustness；
- 论文必须报告共同支撑图和 pre-period balance 表。

---

## 9. 主识别设计

### 9.1 路径一：A-vs-B DID

适用前提：A/B 共同支撑良好。

模型：

\[
Y_{r,t}=\beta ScenarioOpen_{r,t}+\mu_r+\lambda_{p,t}+X_{r,t}+\epsilon_{r,t}
\]

其中：

- \(r\)：城市、区县或园区所在区县；
- \(\mu_r\)：地区固定效应；
- \(\lambda_{p,t}\)：省份×月份固定效应；
- \(X_{r,t}\)：其他政策控制，如 OPC 社区、算力券、免租、创业奖励。

主 outcome：

1. AIEntry；
2. SoloAIEntry；
3. SoloAIShare；
4. AvgCapital；
5. AvgShareholderCount；
6. AIProcurementWins；
7. AIProcurementAmount。

H1–H3 只解释为 first stage，不作为核心贡献。H4，即真实需求响应，是 headline。

### 9.2 路径二：within-treated dose × quality

适用情形：A/B 共同支撑不足。

样本限定为发生过场景开放的 treated 地区，利用场景数量、质量、预算、采购链接差异进行识别。

模型：

\[
Y_{r,t}=\beta_1 ScenarioDose_{r,t}+\beta_2 QualityScore_{r,t}+\mu_r+\lambda_{p,t}+X_{r,t}+\epsilon_{r,t}
\]

或：

\[
Y_{r,t}=\beta HighQualityScenario_{r,t}+\mu_r+\lambda_{p,t}+X_{r,t}+\epsilon_{r,t}
\]

解释：

> 在都开放 AI 场景的地区中，是否“更具体、更有预算、更采购 linked”的场景开放带来更强的 AI 创业进入与真实需求响应？

该设计不能完全解决政策质量内生性，但比“强城市 vs 弱城市”更诚实。

### 9.3 Event study

\[
Y_{r,t}=\sum_{k\neq -1}\beta_k 1[t-FirstScenarioMonth_r=k]+\mu_r+\lambda_{p,t}+X_{r,t}+\epsilon_{r,t}
\]

窗口建议：

- 月度 \(k=-12\) 到 \(k=+12\)；
- 若 post 窗口太短，先做 \(k=-9\) 到 \(k=+6\)。

必须看：

1. 政策前 AIEntry 是否已经上升；
2. 政策前 SoloAIShare 是否已经上升；
3. 政策前 AIProcurement 是否已经上升；
4. placebo outcome 是否同步变化。

---

## 10. 假设体系

### First-stage hypotheses

H1：场景开放促进本地 AI 企业进入。  
H2：场景开放提高新增 AI 企业中的一人企业占比。  
H3：场景开放推动新增 AI 企业组织形态收缩，表现为注册资本和股东数下降。

说明：H1–H3 与已有 GenAI→小企业/一人化进入文献存在重叠，因此只作为 first stage / 设置性结果，不作为本文核心贡献。

### Headline hypotheses

H4：场景开放提高城市/区县层面的 AI 真实需求响应，表现为 AI 政府采购中标数量和金额增加。

H5：场景开放的效果在以下条件下更强：

1. 政策前 AI readiness 更高；
2. 场景质量更高；
3. 政府采购能力更强；
4. 场景需求与本地 AI 供给匹配度更高。

---

## 11. 异质性设计

### 11.1 AI readiness

问题：

> 场景开放是否只有在本地已有 AI 能力时才有效？

变量：

- PreAIFirmStock；
- PreSoloAIFirmStock；
- PreCAC；
- PreGenAIAnnouncement；
- PreAIPatentStock；
- PreAIProcurement。

模型：

\[
Y_{r,t}=\beta_1 ScenarioOpen_{r,t}+\beta_2 ScenarioOpen_{r,t}\times AIReadiness_r+\mu_r+\lambda_{p,t}+\epsilon_{r,t}
\]

预期：

\[
\beta_2>0
\]

解释：

> 场景开放不是凭空创造 AI 创业，而是激活已有 AI 能力。

### 11.2 场景质量

问题：

> 真场景是否比口号式场景更有效？

变量：

- QualityScore；
- HighQualityScenario；
- ProcurementLinkedScenario；
- ScenarioBudget；
- ScenarioCount。

预期：

高质量、采购 linked、预算明确、可申报的场景开放更能提高 AI 采购中标和 AI 企业进入。

### 11.3 政府需求能力

问题：

> 地方政府有没有能力把场景变成订单？

变量：

- GovProcurementScale；
- FiscalSelfSufficiency；
- DigitalGovLevel；
- PublicResourcePlatformActivity；
- PreAIProcurement。

预期：

政府采购能力越强，场景开放对 AI procurement response 的作用越强。

### 11.4 产业匹配

问题：

> 本地 AI 供给与政府开放的场景需求是否匹配？

构造：

先将场景分为：

- 政务治理；
- 医疗；
- 教育；
- 制造质检；
- 文旅；
- 交通；
- 金融；
- 城市安全；
- 工业软件；
- 机器人 / 硬件。

再将政策前 AI 企业或 AI 专利按方向分类，构造：

\[
Fit_r=\sum_s ScenarioShare_{r,s}\times PreAIFirmShare_{r,s}
\]

预期：

产业匹配度越高，场景开放后 AI 采购中标和 AI 企业进入越强。

---

## 12. 机制设计

2026 版只保留三条机制，不做过度复杂的中介链。

### 12.1 机制一：真实需求释放

核心机制：

\[
ScenarioOpen \rightarrow AIProcurementWins / AIProcurementAmount
\]

如果场景开放后 AI 采购中标数量或金额增加，说明政策释放了真实需求。

加强证据：

- 高质量场景效果更强；
- procurement-linked 场景效果更强；
- 有预算 / 有 deadline / 有结果公示的场景效果更强。

### 12.2 机制二：首单机会 / 新供应商进入

在采购中标样本中，若能匹配中标方企业信息，构造：

- young_winner_share：成立 0–3 年企业中标占比；
- local_winner_share：本地企业中标占比；
- SME_winner_share：小微企业中标占比；
- new_supplier_share：过去未中标企业占比；
- one_person_winner_share：一人企业中标占比，若 cell 足够。

若一人企业中标 cell 太小，不放主表。

### 12.3 机制三：能力互补

核心：

\[
ScenarioOpen \times AIReadiness \rightarrow StrongerEffect
\]

解释：

> 场景开放是需求侧政策，但需要本地 AI 能力承接。没有 AI 供给基础的地方，场景清单可能只是政策模仿。

---

## 13. 不建议做的机制

1. 不建议把就业作为主机制。AI 一人企业本身不是就业扩张逻辑。
2. 不建议把 CAC 当主机制。CAC 对微型企业和一人企业适用性有限。
3. 不建议构造复杂文本质量 outcome。此前路线已暴露自构文本 Y 风险。
4. 不建议把算力券实际发放当 2026 主机制。实际发放名单不系统公开。
5. 不建议把 solo_ai_win_count 作为 2026 主结果，除非 cell 先验明确足够。

---

## 14. 表格安排

### Table 1：样本与政策事件

- treated / control 数量；
- 政策事件月份分布；
- 政策层级分布；
- 场景数量分布；
- 质量评分分布；
- A/B pre-period balance；
- 共同支撑图。

### Table 2：first stage — AI 企业进入

Y：

- AIEntry；
- AIEntryShare；
- SoloAIEntry；
- SoloAIShare。

### Table 3：first stage — 组织形态收缩

Y：

- 注册资本；
- 股东数；
- 一人有限责任公司占比；
- 主要人员数，若可得，仅稳健性。

### Table 4：headline — 真实需求响应

Y：

- AIProcurementWins；
- AIProcurementAmount。

这是 2026 版最重要的表。

### Table 5：场景质量异质性

X：

- ScenarioDose；
- QualityScore；
- HighQualityScenario；
- ProcurementLinkedScenario。

Y：

- AIProcurementWins；
- AIProcurementAmount；
- AIEntry；
- SoloAIShare。

### Table 6：AI readiness 异质性

交互：

- ScenarioOpen × PreAIFirmStock；
- ScenarioOpen × PreCAC；
- ScenarioOpen × PreGenAIAnnouncement；
- ScenarioOpen × PreAIPatentStock。

### Table 7：早期企业质量

Y：

- capital_increase_6m；
- shareholder_increase_6m；
- business_scope_expand_6m；
- survival_6m / survival_12m。

### Table 8：稳健性与 placebo

- 非 AI 企业进入；
- 传统行业企业进入；
- 假政策日期；
- 替换 AI firm 关键词；
- 替换 treatment 口径；
- 排除头部城市；
- 只用 A/B matched sample；
- 只用 within-treated sample。

### 2027 扩展表

- firm-level 12m procurement；
- firm-level CAC；
- firm-level 软著 / 专利；
- 入驻社区；
- 获得券补；
- 12 / 18 月 survival。

---

## 15. 变量口径

### 15.1 AI 企业识别

窄口径：

- 人工智能；
- 大模型；
- 生成式人工智能；
- 智能体；
- AIGC；
- 算法开发；
- 机器学习；
- 深度学习。

中口径：

- 窄口径 + 计算机视觉；
- 自然语言处理；
- 智能软件；
- 智能系统；
- 数据智能。

宽口径：

- 中口径 + 软件开发；
- 信息系统集成；
- 互联网数据服务。

主表用窄口径和中口径；宽口径仅稳健性。

### 15.2 一人企业识别

优先级：

1. 企业类型 = 一人有限责任公司；
2. 股东数 = 1；
3. 自然人独资；
4. 股东数 = 1 且注册资本低于地区-行业中位数；
5. 股东数 = 1 且主要人员数 ≤ 3，若主要人员数可得。

主要人员数在消费级企业数据平台可能缺失，因此 H3 主度量依赖注册资本和股东数，人员数只作稳健性。

### 15.3 AI 采购项目识别

关键词：

- 人工智能；
- 大模型；
- 生成式人工智能；
- 智能体；
- AIGC；
- 算法；
- 机器学习；
- 深度学习；
- 计算机视觉；
- 自然语言处理；
- 智慧政务；
- 智慧城市；
- 智能客服；
- 智能问答；
- 智能审批；
- 智能巡检；
- 智能质检；
- AI 平台。

需要排除：

- 普通信息化系统；
- 普通软件开发；
- 普通监控设备；
- 普通数据中心建设；
- 与 AI 无关的智慧城市泛项目。

主表可用窄口径 AI 采购；中口径和宽口径做稳健性。

---

## 16. Robustness 与 placebo

### 16.1 替换 treatment

- scenario_grade >= 3；
- scenario_grade == 4；
- procurement_linked == 1；
- high_quality_scenario == 1；
- ScenarioDose；
- QualityScore。

### 16.2 替换样本

- A-vs-B 样本；
- matched A-vs-B 样本；
- within-treated 样本；
- 剔除北上广深杭；
- 剔除省会；
- 剔除单个大城市 leave-one-out；
- 只保留区县层级政策；
- 只保留官方来源 A 类政策。

### 16.3 Placebo outcome

- 非 AI 企业进入；
- 传统行业企业进入；
- 餐饮 / 零售企业进入；
- 非 AI 采购中标；
- 政策前 AI 采购中标；
- 政策前 AI 企业进入。

### 16.4 Placebo treatment

- 政策日期提前 6 个月；
- 政策日期提前 12 个月；
- 随机打乱政策城市；
- 使用泛 AI 行动方案日期；
- 使用普通创业大赛日期。

---

## 17. Go / No-go 标准

### 17.1 政策数据

| 检查 | Go 标准 |
|---|---|
| 有效场景开放事件 | 至少 15–25 个 |
| treated 地区 | 至少 10 个 |
| control 地区 | treated 的 2 倍以上 |
| 政策日期 | 可识别 |
| 政策层级 | 可识别 |
| 场景质量 | 至少 70% 可评分 |

### 17.2 共同支撑

| 检查 | Go 标准 |
|---|---|
| A/B pre-AI firm stock | 有重叠 |
| A/B GDP / 人口 | 不完全分离 |
| A/B pre-AI procurement | 不完全分离 |
| pretrend | 政策前无明显系统性上升 |

若不满足，则从 A-vs-B 切到 within-treated dose × quality。

### 17.3 主结果

| 结果 | 判断 |
|---|---|
| AIEntry 正向，AIProcurement 也正向 | 强 Go |
| AIEntry 正向，AIProcurement 不动 | 改为“诱导进入但真实需求转化尚未显现” |
| AIEntry 不动，AIProcurement 正向 | 改为“场景开放重塑需求端，不显著影响进入” |
| 两者都不动 | 题目降级或换样本 |
| placebo 同步显著 | 识别失败，需要重做设计 |

---

## 18. 当前最先执行的任务

按顺序执行：

1. 按 `T15_policy_crawl_manual_v0.1.md` 爬取政策事件；
2. 做 50–100 条 AI 采购中标 cell 先验；
3. 整理 15–25 个有效场景开放事件；
4. 构造 A 组和 B 组；
5. 做 A/B 共同支撑检验；
6. 拉重点区域企业注册月度数据；
7. 抓城市/区县级 AI 采购中标；
8. 跑 first-stage DID 和 procurement headline DID；
9. 根据结果决定是否扩全国、扩机制、扩 firm-level matching。

---

## 19. 当前版本的论文定位

2026 中文稿建议标题：

> **场景开放、AI 微型创业与真实需求响应：来自中国重点区域的经验证据**

摘要核心句：

> 本文从需求侧创新政策视角出发，考察地方政府通过场景清单、需求清单、揭榜挂帅和首试首用等方式开放 AI 应用场景，是否能够在 AI 降低创业固定成本的背景下，为 AI 微型企业和一人企业提供真实需求支撑。基于中国重点区域城市/区县月度面板，本文识别场景开放政策对 AI 企业进入、一人化组织形态以及城市级 AI 政府采购中标的影响。研究区分低成本进入与真实需求响应，强调场景开放的经济意义不在于单纯增加企业注册，而在于为早期 AI 创业提供首单机会和市场认证。

---

## 20. 一句话总结

v0.3 的实证设计是：

> 不先追求全国全量，而是用重点区域细粒度政策事件、企业注册和 AI 采购中标数据，识别地方政府场景开放是否先激活 AI 微型创业进入，并进一步带来城市/区县层面的真实需求响应。
