# T15 当前主线文献库 2026-07-02

当前主线：

> 新公司法作为全国制度背景，地方 AI 场景政策作为城市层面的需求侧冲击，观察 AI/轻资产行业的新设企业是否更倾向采用一人有限责任公司这一组织形式。

本目录是整理后的工作库。旧目录未删除，原始证据链仍保留在 `../制度研究`、`../OPC文献`、`../预实验_文献综述_20260702`。

## 分类

| 文件夹 | 用途 |
|---|---|
| `01_closest_competitors` | 最近竞争者和最先读的核心文献 |
| `02_genai_solo_entry` | GenAI、创业进入、小团队/solo entry |
| `03_legal_form_opc` | 一人公司、有限责任、法律组织形式选择 |
| `04_entry_deregulation_company_law` | 进入规制、公司法、注册改革 |
| `05_demand_side_scenario_policy` | 需求侧创新政策、公共采购、场景撮合 |
| `06_china_ai_policy` | 中国 AI 试验区、先导区、场景政策近邻 |
| `07_background_lower_priority` | 形式化、注册、公司选址等背景文献 |
| `08_identification_policy_shocks` | 识别策略、多重政策冲击、DDD、staggered DID、暴露强度和小簇推断 |
| `00_indices_logs` | 网页综述、旧下载日志、优先级判断 |

## 本次新增下载

- `03_legal_form_opc/Bracht_Mahieu_Vanhaverbeke_Legal_Form_Debt_Financing_JBV_2024.pdf`
- `03_legal_form_opc/Edmark_Gordon_Choice_Organizational_Form_Sweden_2012WP.pdf`
- `03_legal_form_opc/Gordon_MacKieMason_Tax_Distortions_Organizational_Form_EconWPA_1994.pdf`
- `05_demand_side_scenario_policy/Guerzoni_Raiteri_Demand_vs_Supply_Side_Technology_Policies_2015.pdf`
- `05_demand_side_scenario_policy/Raiteri_A_Time_To_Nourish_Public_Procurement_Technological_Generality_2015WP.pdf`
- `05_demand_side_scenario_policy/vanWinden_Carvalho_Startup_in_Residence_Intermediation_2019.pdf`
- `06_china_ai_policy/Tian_Li_Liao_Xu_AI_Pilot_Future_Industry_Entry_Geog_2025.pdf`
- `06_china_ai_policy/Zhong_Ding_Lin_Wei_AI_Pilot_Customer_Diversification_FEM_2025.pdf`
- `06_china_ai_policy/ZhouShitong_WangXiaodan_ShiYutang_AI_Pilot_Industrial_Chain_Resilience_KJJB_2025.pdf`

## 2026-07-03 新增：识别策略与多重政策冲击

第五组新增 16 篇，放在 `08_identification_policy_shocks/`。这组不是主题背景，而是服务当前设计的识别问题：AI 政策密集、处理时点错位、区县/城市处理组少、DDD 第三重对照能否吸收政策乱流、暴露强度设计是否可信。

优先读：

1. `08_identification_policy_shocks/Roth_SantAnna_Bilinski_Poe_Whats_Trending_DiD_JE_2023.pdf`
   - 先用综述建立方法地图。
2. `08_identification_policy_shocks/Olden_Moen_Triple_Difference_Estimator_EJ_2022.pdf`
   - 直接服务 DDD 识别假设。
3. `08_identification_policy_shocks/Callaway_SantAnna_DiD_Multiple_Time_Periods_JE_2021.pdf`
   - 处理 staggered DID 的 group-time ATT。
4. `08_identification_policy_shocks/Sun_Abraham_Dynamic_Treatment_Effects_Event_Studies_JE_2021.pdf`
   - 处理传统 event-study 的污染问题。
5. `08_identification_policy_shocks/GoldsmithPinkham_Sorkin_Swift_Bartik_Instruments_AER_2020.pdf`
   - 检查暴露份额/行业暴露设计的识别责任。
6. `08_identification_policy_shocks/Bertrand_Duflo_Mullainathan_Trust_DiD_QJE_2004.pdf`
   - 标准误和 placebo law 的基本警告。
7. `08_identification_policy_shocks/Conley_Taber_Inference_DiD_Small_Number_Policy_Changes_NBER_2005.pdf`
   - 少数政策变化时的推断问题。
8. `08_identification_policy_shocks/MacKinnon_Webb_Wild_Bootstrap_Few_Treated_Clusters_2018.pdf`
   - wild cluster bootstrap 在少处理簇下的局限。

## 仍需手动或浏览器补的核心文献

- Zhou, `AI Industrial Policy and Entrepreneurial Dynamics: Evidence from China's Pilot Zones`
  - SSRN `5496279`，命令行被 Cloudflare 挡住。
- Bao, Lou & Sun, `Generative AI and Entrepreneurial Entry`
  - SSRN `5167018`，命令行被 Cloudflare 挡住。
- Bena, Bian & Giannetti, `Prompted to Start: How Generative AI is Transforming Entrepreneurship`
  - SSRN `5749564`，MCP 只找到 SSRN 元数据。
- Gupta, Qian, Simintzi & Sun, `Generative AI and Entrepreneurship`
  - SSRN `5971474`，命令行被 Cloudflare 挡住。
- Edler & Georghiou, `Public Procurement and Innovation: Resurrecting the Demand Side`
  - ScienceDirect 正式页可定位，命令行未拿到干净 PDF。
- Edler & Yeow, `Connecting Demand and Supply`
  - DOI 页面是 OA，但命令行拿到 ScienceDirect HTML；可浏览器另存。
- Booth, `Limited Liability and the Efficient Allocation of Resources`
  - Northwestern Law Review PDF 浏览器可读，命令行拿到 WordPress 404 包装页。
- Krieger, Funer & Prufer, `The Participation of Young Firms in Public Procurement`
  - EconStor 浏览器可读，命令行被 Anubis 反爬挡住。
- Artunc & Guinnane, `Partnership as Experimentation`
  - OUP/figshare 浏览器可读，命令行保存失败。

## 建议阅读顺序

### 第 1 组：先确认“我们和别人差在哪里”

1. `01_closest_competitors/Cai_etal_AI_as_Cofounder_GenAI_Entrepreneurship_arXiv.pdf`
   - 这是最危险近邻：ChatGPT 冲击、中国注册数据、小企业、股东数更少。
   - 读法：只抓研究问题、数据、识别、他们怎么定义小企业/股东数/团队规模。

2. `01_closest_competitors/Tian_Li_Liao_Xu_AI_Pilot_Future_Industry_Entry_Geog_2025.pdf`
   - 中文城市 AI 试验区 -> 未来产业企业进入。
   - 读法：看处理变量是不是国家 AI 试验区，看它有没有碰组织形式。

3. `01_closest_competitors/Zhong_Ding_Lin_Wei_AI_Pilot_Customer_Diversification_FEM_2025.pdf`
   - AI 先导区 -> 客户配置多元化，最能帮我们写“需求侧/客户获取”机制。

4. 手动补后读：Zhou, `AI Industrial Policy and Entrepreneurial Dynamics`
   - 如果它已经做了 AI pilot zones -> firm entry，就是我们必须正面对比的竞争者。

### 第 2 组：组织形式机制

5. `03_legal_form_opc/Li_Huan_One_Member_Company_Legislative_Evolution_Judicial_Drive_2023.pdf`
   - 中国一人公司制度理解入口。

6. `03_legal_form_opc/Bracht_Mahieu_Vanhaverbeke_Legal_Form_Debt_Financing_JBV_2024.pdf`
   - 法律形式不是中性标签，会向债权人释放风险信号。
   - 对我们最重要的启发：一人 LLC 的效应应更强出现在轻资产、低外部融资需求行业。

7. `03_legal_form_opc/Edmark_Gordon_Choice_Organizational_Form_Sweden_2012WP.pdf`
   - 组织形式选择是税、有限责任、外部融资、最低资本和法律成本的综合决策。

### 第 3 组：场景政策机制

8. `05_demand_side_scenario_policy/vanWinden_Carvalho_Startup_in_Residence_Intermediation_2019.pdf`
   - 政府需求如何被翻译、撮合、验证，最像“场景开放/揭榜挂帅”的机制。

9. `05_demand_side_scenario_policy/Guerzoni_Raiteri_Demand_vs_Supply_Side_Technology_Policies_2015.pdf`
   - 需求侧政策 vs 供给侧政策，帮助我们区别“场景政策”与泛补贴/试验区。

10. `05_demand_side_scenario_policy/Raiteri_A_Time_To_Nourish_Public_Procurement_Technological_Generality_2015WP.pdf`
    - 公共采购的需求拉动与认证/背书效应。

### 第 4 组：制度背景和识别写法

11. `04_entry_deregulation_company_law/Cheng_Ding_Liu_Entry_Deregulation_Minimum_Capital_China_2024.pdf`
    - 中国注册改革最近邻，尤其注意 single-shareholder 相关异质性。

12. `04_entry_deregulation_company_law/Barwick_Chen_Li_Zhang_Entry_Deregulation_China_Business_Registration_Reform_2025.pdf`
    - 中国商事登记改革的高质量背景文献。

13. `04_entry_deregulation_company_law/Klapper_Laeven_Rajan_Entry_Regulation_Barrier_Entrepreneurship_NBER_2004.pdf`
    - 行业自然进入倾向 × 国家规制，是我们“行业暴露 × 城市政策”的方法近邻。

## 我的读法建议

如果主人明天就要组会，不要从大综述读起，直接读这 4 篇：

1. Cai et al. `AI as Co-founder`
2. Tian et al. `国家新一代人工智能创新发展试验区对未来产业企业进入的影响`
3. Zhong et al. `人工智能应用与企业客户配置多元化`
4. Bracht et al. `The Signaling Value of Legal Form`

这四篇读完，就能回答三个关键问题：

- 近邻文献有没有已经把题做完？
- 我们的 X 到底是不是“地方场景需求侧政策”，而不是泛 AI 政策？
- 为什么 Y 是一人 LLC，而不是单纯 firm entry？

## QA

- 新库当前 PDF 数：62。
- 已清理命令行误保存的 HTML 伪 PDF。
- `file` 检查没有发现非 PDF 文件混在 `.pdf` 里。
- 若后续手动下载 SSRN/ScienceDirect/OUP/EconStor PDF，优先放入对应分类，并在 `00_indices_logs` 补一条下载记录。
