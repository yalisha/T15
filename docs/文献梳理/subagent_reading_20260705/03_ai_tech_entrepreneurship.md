# 03 AI 技术、GenAI 与创业进入

阅读范围：按 `generate_literature_card_html.py` 中 `group="ai_tech"` 的 5 条文献核对；其中 `AI_as_Cofounder_GenAI_for_Entrepreneurship.pdf` 与 `Cai_etal_AI_as_Cofounder_GenAI_Entrepreneurship_arXiv.pdf` 标题、作者、arXiv 号和正文内容一致，视作同一篇的重复保存，不作为独立证据。主要 PDF 目录为 `当前主线_文献库_20260702/02_genai_solo_entry/`，并交叉核对了 `01_closest_competitors/` 的近邻副本。

## 先给结论

1. **已有文献已经非常直接地做了 “GenAI/ChatGPT -> 创业进入”。** Cai et al. 使用中国企业注册数据，围绕 ChatGPT 发布和本地 AI 人力资本暴露做 DiD，Y 已包括新设企业数、小企业进入、注册资本、股东数、执行团队规模和首次创业者。T15 不能再写“AI 技术促进创业进入是未被研究的空白”，也不能写“没人看股东数/团队规模”。

2. **AI/GenAI 影响进入的主机制不是单一的“创业热情”，而是降低启动所需互补投入。** 本组反复出现的机制包括：固定成本下降；编码、文案、市场调研、法务草拟等专业任务被工具化；创始人经验约束放松；融资/共同出资需求下降；管理和运营劳动被部分替代；高 AI 暴露行业的预期回报上升；应用层新机会增加。

3. **“solo / 小团队进入”已有证据，但质量结论是分裂的。** Kim et al. 在 Product Hunt 上发现 ChatGPT 后 solo entry 增加，尤其是原本更依赖团队的类别；但 Top 10 / Top 30 的高排名项目中团队份额反而上升。也就是说，可以写“AI 降低 solo 尝试门槛”，不能写“AI 使 solo 创业全面替代团队”或“solo 项目质量更高”。

4. **Cai et al. 已经碰到了 T15 最敏感的“股东数/团队规模”邻近边界。** 他们的股东数下降和 executive team size 下降，已经是“组织更轻量化”的直接证据。我们的 T15 若继续用“一人有限责任公司 / 股东人数=1 / 法律组织形式选择”作为 Y，必须强调差异：他们研究的是 ChatGPT 技术冲击下的进入与轻量化组织结构；我们研究的是新公司法背景下，地方 AI 场景政策/需求侧冲击是否改变正式法律组织形式选择。

5. **Gallacher 的美国证据支持“AI 暴露行业进入更多/更轻”，但识别弱于 Cai。** 它使用美国 Census Business Formation Statistics 和 Felten AIIE 行业暴露，发现高 AI 暴露行业在 2024 中后期以后 business applications 增长更快；作者明确说不能排除行业趋势混淆。因此它适合作为机制和行业暴露度量参考，不适合作为强因果主证据。

6. **Azoulay, Krieger & Nagaraj 不是进入实证文献，而是 AI 产业组织/应用层机制文献。** 它的价值是提醒：foundation model 层可能集中，创业机会更可能发生在 application layer，且受到 compute、API、数据、模型服务和平台治理约束。这能支撑“地方场景开放/需求侧政策帮助应用层创业”的理论桥，但不能当作 firm entry 的估计结果。

7. **T15 当前能保留的贡献口径应从“AI 促进进入”收窄为“AI 场景政策改变进入的组织形式”。** 最稳的写法是：既有文献已证明 GenAI 降低进入门槛并推动轻量化/solo-type entry，但尚未把中国新公司法后的 one-person LLC 法律形式选择，和地方 AI 场景政策这一需求侧制度冲击连接起来。

## 机制拆解

| 机制 | 本组证据 | 对 T15 的可用边界 |
|---|---|---|
| 固定成本下降 | Cai 解释 ChatGPT 可自动化营销、客户互动、软件开发；Gallacher 解释 LLM 降低 legal drafting、coding、market research、content creation 等启动成本。 | 可写成“AI 使小规模/单人组织形式更可行”的机制。不要写成政策本身必然降低注册成本。 |
| 人力/经验替代 | Cai 发现高 AI grid 中小企业 serial entrepreneur 比例下降，说明 first-time founders 更多；executive team size 下降。 | 可支撑“一人公司吸引力上升”的逻辑，但要标成机制推断，不能说已有文献直接证明 one-person LLC。 |
| 融资/共同出资需求下降 | Cai 发现新设企业 shareholder number 下降，解释为对外部资本或共同出资人的依赖降低。 | 与股东人数=1 高度相关，是最近邻威胁；我们必须强调 Y 是正式法律形式/一人 LLC，而非一般股东数。 |
| 下游应用机会 | Cai 的高 downstream / high entrepreneurship-helpfulness 行业更强；Azoulay 认为新进入更可能集中在 application layer。 | 可支撑“AI 场景政策作为需求侧/应用侧机会”的理论。 |
| 生产率/预期收益上升 | Gallacher 把 AI 暴露行业进入增加解释为成本下降或生产率提高，二者未分解。 | 可作为行业暴露机制，不要当作已被强识别的因果机制。 |
| 低承诺实验 | Kim 发现 solo 项目 one-shot entry 增加、product distinctiveness 上升。 | 可提醒：新增单人/小团队进入不等于高质量创业；T15 不应把 OPC 增加直接解释为高质量创新。 |
| 团队优势仍存在 | Kim 发现 Top 10/Top 30 中 team-based venture 份额上升。 | 可作为边界：AI 支持进入端轻量化，但高质量结果仍可能需要团队互补能力。 |

## 对 T15 写法的红线与可用表述

### 不能再写

- 不能写“AI/GenAI 对创业进入的影响还缺少直接证据”。Cai 和 Gallacher 已经直接研究技术冲击/AI 暴露与进入。
- 不能写“尚无文献研究 AI 对 solo entrepreneurship、小团队或股东数的影响”。Cai 已看 shareholders 和 executive team size；Kim 已看 solo/team/team size。
- 不能把 ChatGPT 技术冲击、行业 AI 暴露、国家 AI 试验区、地方 AI 场景政策混成同一个 X。它们的制度含义不同。
- 不能写“AI 让 solo 创业质量更好”或“AI 使团队不再重要”。Kim 的高质量结果方向相反。
- 不能把“新增一人公司/股东数=1”直接解释为“AI 能力提升”或“高质量创业”。本组证据最多支持 entry friction 下降和组织轻量化。
- 不能把 one-person LLC 当作完全没人碰过的组织结构维度；它与 Cai 的 shareholder number 已经很近。

### 还可以写

- 可以写“既有文献表明 GenAI 降低进入门槛，并使进入端组织更轻量化：小企业、少股东、小团队、首次创业者更受影响。”
- 可以写“既有文献主要处理技术冲击或行业暴露，而非地方 AI 场景政策这种需求侧制度冲击。”
- 可以写“既有文献看到了股东数/团队规模，但没有把新公司法后的正式法律组织形式选择（一人有限责任公司）作为核心 Y。”
- 可以写“地方 AI 场景政策可能通过需求验证、应用场景、客户获取和公共背书，使轻资产 AI 应用创业更适合低股东数/一人 LLC 形式。”
- 可以写“若发现 OPC share 上升，只能解释为组织形式选择更轻量化/有限责任形式更可行，不能直接上升到创业质量或创新绩效。”

## 逐篇表格

| 文献 | 本地文件 | X / 处理变量 | Y / 团队与股东相关变量 | 数据 | 识别 / 方法 | 主要发现 | 对 T15 的含义 |
|---|---|---|---|---|---|---|---|
| Cai et al. (2025), **AI as "Co-founder": GenAI for Entrepreneurship** | `02_genai_solo_entry/Cai_etal_AI_as_Cofounder_GenAI_Entrepreneurship_arXiv.pdf`; `01_closest_competitors/` 也有同名副本 | ChatGPT 2022-11 发布作为全球 GenAI 冲击；grid 是否有 2010-2019 AI invention patent 作为高 AI 人力资本暴露。 | grid-quarter 新设企业数；小企业（注册资本 < 100 万 RMB）/大企业；serial entrepreneur share；total shareholders；individual shareholder share；executive team size；AI upstream/downstream/entrepreneurship helpfulness 行业分组。 | 中国 2021-2024 全量企业注册数据，12,820,211 家新设企业；2010-2019 AI 专利 340,771 件；H3 resolution-7 网格 166,156 个，构造 grid-quarter panel。 | DiD：`Post x HighAI`，含 city x quarter FE 与 grid x calendar-quarter FE，城市聚类 SE；配套 event study、non-AI patents placebo、prior firm entry residualization、随机 high-AI label、排除北上粤、AI-active grids 内比较、附近 non-AI grids matching、不同小企业资本阈值。 | 基准：高 AI grids 在 ChatGPT 后每 grid-quarter 新设企业 +5.038；小企业 +7.704；大企业 -3.120。机制：小企业 serial entrepreneur share -2.456pp；total shareholders -0.021；executive team size -0.016；下游/高创业帮助行业更强。 | 最大近邻威胁。它已经证明 GenAI 技术冲击促进中国小企业进入，并减少股东数和团队规模。T15 不能再把“AI 技术 -> 进入/少股东”当空白；只能转向“地方场景政策 -> one-person LLC 法律形式选择”。 |
| Kim, Kang & Song (2026), **Generative AI Fuels Solo Entrepreneurship, but Teams Still Lead at the Top** | `02_genai_solo_entry/Generative_AI_Fuels_Solo_Entrepreneurship.pdf`; `01_closest_competitors/` 也有副本 | ChatGPT-3.5 2022-11-30 发布；核心比较是 solo ventures vs team ventures 在前后变化中的差异。 | Product Hunt 新产品 launch 数；solo/team entry；team size bins；one-shot entry（12 个月内无更新）；product distinctiveness；Top 10/30/50/All ranking tiers 中 team share。 | Product Hunt 2020-04-01 至 2025-07-31 超过 160,000 个产品 launch；平台记录 maker/team size、类别、更新、投票/排名。 | solo vs team 月度 entry 的 DiD 和 event study，founding-structure FE 与 time FE，月聚类 SE；类别层面 pre solo share 与 post solo share change 回归；ranking tier pre-post LPM。 | entry 增加由 solo founders 更强驱动，主 DiD `Post x Treat=0.264***`；到 2025 solo entry 相对 team entry 的 event coefficient 为 0.621。solo share 增幅在原本 team-heavy 类别更大。solo one-shot rate 由 95.1% 到 97.0%；solo product distinctiveness 增幅更大。Top 10 team share 由 49.7% 到 53.0%，Top 30 也上升。 | 支持“AI 降低 solo entry 门槛”，但同时给出质量边界：高质量/高排名仍偏团队。T15 若用 OPC/单股东，必须避免把单人化解释为更高质量。 |
| `AI_as_Cofounder_GenAI_for_Entrepreneurship.pdf`，重复保存 | `02_genai_solo_entry/AI_as_Cofounder_GenAI_for_Entrepreneurship.pdf` | 与 Cai et al. 相同：同标题、同作者、同 arXiv 号 `2512.06506v1`、同日期 2025-12-06。 | 与 Cai et al. 相同。 | 与 Cai et al. 相同。 | 与 Cai et al. 相同。 | SHA 与另一个文件不同，但正文抽取显示为同一工作稿，不提供独立发现。 | 不应在文献表里当第二篇独立文献计数。 |
| Azoulay, Krieger & Nagaraj (2024), **Old Moats for New Models: Openness, Control, and Competition in Generative AI** | `02_genai_solo_entry/Azoulay_Krieger_Nagaraj_Old_Moats_New_Models_NBER_2024.pdf` | 无实证处理变量。讨论 GenAI foundation model 行业结构、开放性、互补资产和进入壁垒。 | 无 firm entry/solo/team/shareholder 的实证 Y。关注 foundation layer 与 application layer 的竞争格局。 | 创新经济学/产业组织理论综述与机制分析，不是微观数据实证。 | 概念框架：appropriability 与 complementary assets；讨论 compute、model serving/inference、safety/governance、benchmarks、非公开训练数据、data network effects。 | 预测 foundation model 层可能集中，新进入更可能被限制在 application layer；若开放模型或政策改善互补资产可得性，创业实验成本会下降。 | 可作为 T15 “场景政策/需求侧开放支持应用层创业”的理论支撑；不能作为 AI 促进创业进入的估计结果。 |
| Gallacher (2026), **Firm Entry and AI Exposure: Evidence from US Industries** | `02_genai_solo_entry/Gallacher_Firm_Entry_AI_Exposure_US_Industries.pdf` | 行业 AI exposure：Felten, Raj & Seamans AIIE，2-digit/3-digit NAICS；ChatGPT 2022-11 前后。 | 美国 Business Formation Statistics 中 business applications；robustness 包括 corrected applications、high-propensity applications、applications with planned wages、seasonally adjusted formations within 4/8 quarters。没有 team/shareholder 变量。 | Census Bureau BFS 月度 2-digit NAICS 到 2026-03；周度 3-digit NAICS 到 2025-12；AIIE 用 BLS OES 2019 employment-weighted aggregation。 | 2022-10 到 2026-03 各行业 business applications 增长率对 AIIE 的横截面回归；panel event study：`log(BA_it)=sector FE + month FE + event-month x AIIE`，按 sector 聚类；3-digit 加权 event study；WFH/LM-AIIE/state robustness。 | 2-digit 横截面 AIIE 系数 +15.030pp（OLS）/+11.900pp（WLS）；event study 显示 2023 初短暂出现、2024 初淡化、2024-04/05 后重新持续显著增强。作者明确承认不能排除 sector-specific trends。解释机制是固定成本下降和生产率提高；并提出 wage-light/solopreneur composition 的可能。 | 可借用 AI 行业暴露、进入 funnel 和 wage-light 机制；识别强度有限，不能当作严格因果。对 T15 的作用是证明“行业 AI 暴露与轻量进入”是合理机制，不是主贡献。 |

## 和当前 T15 的最短可用定位

现有文献已经回答了“GenAI 是否促进创业进入”和“是否让进入端更小团队/少股东”：答案大体是会，尤其在 AI 暴露高、下游应用、融资需求弱、适合低成本实验的场景中。但这也意味着 T15 不能把主问题写成泛泛的 AI 促进创业。

T15 还可站住的版本是：在新公司法降低一人公司制度负担的全国背景下，地方 AI 场景政策作为需求侧应用机会冲击，是否使 AI/轻资产行业的新设企业更倾向选择 one-person LLC 这一正式法律组织形式。这里的创新点不是“AI 带来更多企业”，而是“AI 应用需求 + 公司法制度背景下，进入者如何选择更轻量的法律组织形式”。
