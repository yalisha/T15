# 05 识别策略、多期 DID、DDD 与政策乱流

阅读范围：按 `generate_literature_card_html.py` 中 `group="identification"` 的 16 篇文献核对；PDF 主要来自 `当前主线_文献库_20260702/08_identification_policy_shocks/`。本组是方法约束，不是主题背景。结论直接服务 T15 当前问题：地方 AI 场景政策作为 X，一人 LLC 占比 / 组织形式选择作为 Y。

## 先给结论

1. **多期 DID/TWFE/event study 最大风险不是“标准误小一点”，而是估计量本身可能不是你以为的效应。** 在 staggered adoption、动态效应和异质处理效应下，传统 TWFE 会把已处理组拿来当控制组，产生 forbidden comparisons、负权重和反号风险；传统 lead/lag event study 的 pre 系数也可能被其他时期处理效应污染。

2. **不要把“pre-trend 不显著”写成“平行趋势成立”。** Roth 读到的核心警告是：pre-trend 检验可能低功效，且把“通过预检验”作为继续估计的条件会产生选择性偏误。最低限度应报告 robust event-study 图、pre-test power / 经济量级、以及 Rambachan-Roth 式敏感性分析。

3. **DDD 能吸收的是“第三维两边相同的 DID 偏误”，不是自动清洗脏政策。** Olden & Møen 的关键点是：DDD 不要求两个 DID 各自无偏，但要求两个 DID 的偏误相同。放到 T15，行业维度或组织形式维度只能吸收共同政策乱流；若 AI 场景政策城市本来就让高 AI 行业相对低 AI 行业走出不同趋势，DDD 仍然会偏。

4. **少 treated clusters 时，常规聚类标准误和 wild cluster bootstrap 都不能当保险丝。** Bertrand et al. 说明多期 DID 的序列相关会制造大量假显著；Conley & Taber 说明少数政策变化下点估计不应被视为常规一致；MacKinnon & Webb 进一步说明 few treated clusters 下 wild cluster bootstrap 也可能失灵，尤其 restricted / unrestricted bootstrap p 值分裂时不能信。

5. **地方 AI 场景政策的“政策乱流”必须用设计吸收，不能靠多塞控制变量。** 最低配置应在地区 × 行业 × 月层面做 DDD：地区政策时点 × 高 AI 暴露行业，因变量是行业内一人 LLC 占比；放地区 × 月 FE 吃掉本地所有月度政策冲击，放行业 × 月 FE 吃掉全国行业冲击，再用政策前 AI 基础 × 月 FE 或分层 × 月 FE 处理 DeepSeek / AI 热潮对 AI 强区的差异化冲击。

6. **如果只剩城市 × 月的一人 LLC 占比，没有行业 AI 暴露或组织形式对照维度，就达不到最低因果配置。** 那只能写描述性 / 相关性，不能声称地方场景政策导致组织形式变化。

7. **AI 暴露或 shift-share 式暴露变量也要说明识别责任。** Goldsmith-Pinkham et al. 要求说清楚是 shares 外生；Borusyak-Hull-Jaravel 要求说清楚是 many exogenous shifts。T15 若用行业 AI exposure 作为第三维，不必把它说成 IV，但必须做 exposure 口径、权重集中度、pre-trend balance 和替代 exposure 稳健性。

## 逐篇表格

| 文献 | 本地 PDF | 读到的核心识别点 | 对 T15 的直接约束 |
|---|---|---|---|
| Roth, Sant'Anna, Bilinski & Poe (2023), **What's Trending in Difference-in-Differences?** | `08_identification_policy_shocks/Roth_SantAnna_Bilinski_Poe_Whats_Trending_DiD_JE_2023.pdf` | 把新 DID 文献分成三类：错位处理 / 异质效应、平行趋势违背、推断问题。建议明确 comparison group、target parameter、平行趋势假设和推断层级。 | T15 不能只报 TWFE 主表。必须说明处理组、比较组、估计目标、聚类层级，并配 heterogeneity-robust staggered DID / DDD。 |
| Callaway & Sant'Anna (2021), **Difference-in-Differences with Multiple Time Periods** | `08_identification_policy_shocks/Callaway_SantAnna_DiD_Multiple_Time_Periods_JE_2021.pdf` | 提出 group-time ATT(g,t)，再按明确权重聚合；可用 never-treated 或 not-yet-treated，比 TWFE 的隐含权重透明。 | 若 T15 用首次场景政策月份作为 cohort，应优先报告 ATT(g,t) / event aggregation，而不是单个 TWFE 系数。 |
| Sun & Abraham (2021), **Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects** | `08_identification_policy_shocks/Sun_Abraham_Dynamic_Treatment_Effects_Event_Studies_JE_2021.pdf` | 传统 TWFE leads/lags 会被其他 relative periods 的效应污染；表面 pretrend 可由处理效应异质性制造。提出 interaction-weighted estimator。 | T15 的政策事件图不能用传统 leads/lags 作为唯一证据；至少用 Sun-Abraham IW 或同类稳健 event-study。 |
| Goodman-Bacon (2021 WP 2018), **Difference-in-Differences with Variation in Treatment Timing** | `08_identification_policy_shocks/GoodmanBacon_DiD_Variation_Treatment_Timing_NBER_2018.pdf` | TWFE 是所有 2×2 DID 的加权平均；已处理组可当控制组，动态效应变化会被扣掉。 | 如果 T15 硬跑 TWFE，必须做 Bacon decomposition / 比较组审计；更好的做法是不用传统 TWFE 当主识别。 |
| de Chaisemartin & D'Haultfoeuille (2020), **Two-Way Fixed Effects Estimators with Heterogeneous Treatment Effects** | `08_identification_policy_shocks/DeChaisemartin_DHaultfoeuille_TWFE_Heterogeneous_Treatment_Effects_AER_2020.pdf` | TWFE 权重可为负；异质效应下系数可能与所有组期真实效应反号。提供权重诊断和替代 estimator。 | T15 若出现“政策系数显著”，先查权重和 switching cells，不许直接解释成平均政策效应。 |
| Borusyak, Jaravel & Spiess (2024), **Revisiting Event Study Designs** | `08_identification_policy_shocks/Borusyak_Jaravel_Spiess_Revisiting_Event_Study_Designs_REStud_2024.pdf` | 用 untreated observations 估计未处理潜在结果，再对 treated observations 做 imputation；方法适用于 time-varying controls、DDD 和部分非二元 treatment。 | T15 的首选主估计器之一。适合把 DDD 转成明确目标后，用 imputation event-study 做动态效应和 pre-trend 测试。 |
| Athey & Imbens (2018/2022), **Design-Based Analysis in DID with Staggered Adoption** | `08_identification_policy_shocks/Athey_Imbens_Design_Based_DiD_Staggered_Adoption_NBER_2018.pdf` | 从处理时点随机分配 / assignment process 出发理解 staggered adoption，而不是只写回归式。 | 地方 AI 场景政策时点明显有选择性，T15 不能暗示 adoption date as-if random；需要同类 AI 政策活跃地区作 control，并用 pre-policy AI 基础分层。 |
| Rambachan & Roth (2023), **A More Credible Approach to Parallel Trends** | `08_identification_policy_shocks/Rambachan_Roth_More_Credible_Parallel_Trends_REStud_2023.pdf` | 不强求平行趋势完全成立，而是约束 post violation 与 pre-trends 的关系，给出 robust confidence sets 和 breakdown sensitivity。 | T15 若 pretrend 不完美，应报告“需要多大平行趋势违背才推翻结论”，而不是删样本直到 pre 系数不显著。 |
| Roth (2022), **Pretest with Caution** | `08_identification_policy_shocks/Roth_Pretest_With_Caution_AERI_2022.pdf` | pre-trend tests 低功效；条件化于通过 pre-test 会扭曲估计和置信区间。 | T15 的 event-study 前导项只能作为诊断，不是通行证；应做 power / non-inferiority / HonestDiD。 |
| Olden & Møen (2022), **The Triple Difference Estimator** | `08_identification_policy_shocks/Olden_Moen_Triple_Difference_Estimator_EJ_2022.pdf` | DDD 是两个 DID 的差，但识别不要求两个 DID 都无偏，而要求两个 DID 的偏误相同；函数形式本身是识别假设。 | T15 可以用 DDD 吸收地区层政策乱流，但必须说明第三维为何承载同类偏误；levels、log、share 的选择要有理由。 |
| Goldsmith-Pinkham, Sorkin & Swift (2020), **Bartik Instruments** | `08_identification_policy_shocks/GoldsmithPinkham_Sorkin_Swift_Bartik_Instruments_AER_2020.pdf` | Bartik 常等价于用 shares 作工具；识别责任通常落在 shares 外生性，并需看 Rotemberg weights、correlates、pre-trends、over-ID。 | 若 T15 构造“行业 AI 暴露 × 地方政策”，要报告高权重行业、暴露变量与政策前趋势 / 地区特征的关系。 |
| Borusyak, Hull & Jaravel (2022), **Quasi-Experimental Shift-Share Research Designs** | `08_identification_policy_shocks/Borusyak_Hull_Jaravel_Quasi_Experimental_Shift_Share_REStud_2022.pdf` | 另一条路径是 many exogenous shocks；SSIV 可等价为 shock-level regression，要求 shocks 足够多且分散，并做 exposure-robust inference。 | T15 若声称某个 exposure 来自外生 shock，就要证明 shocks 多且分散；否则不要把 exposure 设计包装成强 IV。 |
| Borusyak, Hull & Jaravel (2024/2025), **A Practical Guide to Shift-Share Instruments** | `08_identification_policy_shocks/Borusyak_Hull_Jaravel_Practical_Guide_Shift_Share_NBER_2024.pdf` | 给出两条 checklist：many exogenous shifts vs exogenous shares；effective number of shifts 小、shifts 内生或 shares 太泛时不宜使用。 | T15 用 AI exposure 只作异质性维度时，也应做有效权重数、替代 exposure、balance tests；不要把太少的“政策 shock”当 many shocks。 |
| Bertrand, Duflo & Mullainathan (2004), **How Much Should We Trust DID Estimates?** | `08_identification_policy_shocks/Bertrand_Duflo_Mullainathan_Trust_DiD_QJE_2004.pdf` | 多期 DID 中 outcome 和 treatment 高序列相关，常规 SE 严重低估；placebo laws 可出现大量假显著。聚类、block bootstrap、pre/post collapse 各有条件。 | T15 月度注册数据必须按政策分配层级聚类，并报告序列相关处理；不能按企业或行业 cell 聚类来制造精度。 |
| Conley & Taber (2005/2011), **Inference with DID with a Small Number of Policy Changes** | `08_identification_policy_shocks/Conley_Taber_Inference_DiD_Small_Number_Policy_Changes_NBER_2005.pdf` | 少政策变化时，点估计不应按常规大样本一致性理解；可用大量未处理组残差估计有限样本分布，但有强同质性条件。 | 若 T15 clean treated 地区很少，应降格为 pilot / 描述；可补 Conley-Taber / permutation，但不能用常规 p 值撑因果。 |
| MacKinnon & Webb (2018), **The Wild Bootstrap for Few (Treated) Clusters** | `08_identification_policy_shocks/MacKinnon_Webb_Wild_Bootstrap_Few_Treated_Clusters_2018.pdf` | few treated clusters 下 cluster-robust t 和 wild cluster bootstrap 都可能失败；restricted 和 unrestricted WCB p 值差很大时不能信。 | T15 若只有个位数 treated 城市 / 区县，wild cluster 不是救命工具；必须做 leave-one-treated-out、randomization/permutation，并收窄结论。 |

## 对 T15 的最低识别配置

### 1. 数据层级

最低可写成准因果的单元不是城市 × 月，而是：

```text
地区 r × 行业 s × 月 t
```

其中地区可以是城市或区县，但必须与政策层级匹配；行业至少要能分高 AI 暴露 / 低 AI 暴露。因变量优先用：

```text
OPC_share_{r,s,t} = 一人 LLC 新设数 / 全部 LLC 新设数
```

如果能做长表，更好：

```text
Y_{r,s,t,g} = 新设数量,  g ∈ {一人 LLC, 非一人 LLC}
```

只有城市 × 月总 OPC share 时，不能有效吸收 AI 政策乱流，只能作为描述性图表。

### 2. 主处理

主 treatment 不用泛 AI 政策，使用可核验的地方 AI 场景政策：

```text
ScenarioOpen_{r,t} = 1[首次出现 grade >= 3 的场景清单 / 需求清单 / 揭榜挂帅 / 首试首用]
```

`grade==4`、累计场景数、预算 / 采购绑定只做强度和异质性，不要一开始就把连续剂量当唯一主识别。

### 3. 主模型

最小 DDD share 模型：

```text
OPC_share_{r,s,t}
  = beta * ScenarioOpen_{r,t} * HighAI_s
  + FE_{r,s}
  + FE_{r,t}
  + FE_{s,t}
  + controls / stratified shocks
  + error_{r,s,t}
```

解释：

- `FE_{r,t}` 吸收地区-月份层面的所有共同冲击：本地创业潮、地方其他 AI 政策、公司法全国冲击在本地的平均表现、DeepSeek 的本地平均冲击。
- `FE_{s,t}` 吸收全国行业-月份冲击：AI 行业热度、行业景气、全国技术冲击。
- `FE_{r,s}` 吸收地区-行业固定差异。
- 还要加 `PreAIBase_r × HighAI_s × month_t` 或按政策前 AI 基础分层后放 `Tier_r × HighAI_s × month_t`，否则 DeepSeek 对 AI 强区的差异化冲击会伪装成政策效应。

若使用长表，核心是：

```text
ScenarioOpen_{r,t} * HighAI_s * OnePerson_g
```

但必须配齐低阶交互或高维 FE，避免把整体进入、AI 行业进入、一人 LLC 全国变化混进三重交互。

### 4. 估计器

主结果不要只用普通 TWFE。最低限度：

- 把 DDD 转成 transformed outcome，例如 `高 AI 行业 OPC_share - 低 AI 行业 OPC_share`，再用 Callaway-Sant'Anna / Borusyak-Jaravel-Spiess 做 staggered DID。
- 或在地区-行业月面板上用 Sun-Abraham / BJS imputation event-study，报告 cohort-relative 动态效应。
- TWFE 只放 appendix，并配 Goodman-Bacon / de Chaisemartin-D'Haultfoeuille 权重诊断。

### 5. 必做稳健性

1. **事件研究**：政策前 lead 平稳只是诊断；要用稳健 event-study，不用传统 TWFE lead/lag。
2. **平行趋势敏感性**：报告 Roth pretest power 或 Rambachan-Roth breakdown value。
3. **DeepSeek 窗口**：剔除 2025-01 至 2025-03；另报 `PostDeepSeek × ScenarioDose` 作为机制异质性，不当普通控制变量。
4. **政策乱流 controls**：用 AI-policy-active but no scenario 的地区作核心 control；剔除仅有算力券、免租、创业奖励、泛行动方案的伪场景。
5. **placebo outcomes**：低 AI 行业 OPC share、非 LLC 组织形式、餐饮 / 零售一人公司，理论上不应同步上升。
6. **placebo timing**：政策月提前 6 / 12 个月；随机重排政策月份和 treated 地区。
7. **少簇推断**：按政策分配层级聚类；报告 wild cluster 的 restricted / unrestricted p 值、randomization inference、leave-one-treated-region-out。若 treated clusters 太少且结论靠一两个地区，降格为 pilot。
8. **exposure 稳健性**：高 AI 行业定义、连续 AI exposure、剔除最高权重行业、政策前 balance / pre-trend。

### 6. 停止线

如果不能同时满足：

- 至少 10 个以上有效 treated 地区，且不是单省单城扛结果；
- 政策前动态没有明显同向预趋势；
- 剔除 DeepSeek 窗口后方向不崩；
- placebo outcome 不显著；
- leave-one-treated-region-out 不由一个地区决定；

则 T15 这条地方 AI 场景政策路线只能写“描述性响应 / 关联证据”，不能写因果 DID / DDD 主文。
