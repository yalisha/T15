from __future__ import annotations

import html
import json
from pathlib import Path


BASE = Path("/Users/mac/computerscience/23实证选题探索/T15/docs/文献梳理")
INDEX = BASE / "T15_OPC_AI场景政策_文献梳理_20260703.html"
CARD_DIR = BASE / "T15_lit_cards_20260703"
ZOTERO_MAP = BASE / "zotero_link_map_20260703.json"
PDF_INDEX_PREFIX = "../../bib/当前主线_文献库_20260702/"
PDF_CARD_PREFIX = "../../../bib/当前主线_文献库_20260702/"
XMIND_OVERVIEW = "xmind/T15_文献梳理总览_五组53篇_20260704.xmind"
XMIND_README = "xmind/README_XMind工作流_20260704.md"


GROUPS = [
    ("ai_policy", "第一组：AI 政策对创业、企业进入与企业行为的影响"),
    ("one_person", "第二组：一人公司、单一股东公司与法律组织形式"),
    ("ai_tech", "第三组：AI 技术、生成式 AI 与创业进入"),
    ("entry_background", "第四组：进入规制、注册改革与创业制度背景"),
    ("identification", "第五组：识别策略、多重政策冲击与稳健推断"),
]


PAPERS = [
    {
        "id": "tian_li_liao_xu_2025",
        "group": "ai_policy",
        "title": "国家新一代人工智能创新发展试验区对未来产业企业进入的影响",
        "authors": "田彩红、李琳、廖斌、徐洁，2025",
        "pdf": "06_china_ai_policy/Tian_Li_Liao_Xu_AI_Pilot_Future_Industry_Entry_Geog_2025.pdf",
        "question": "国家新一代人工智能创新发展试验区政策是否促进未来产业企业进入？",
        "conclusion": "试验区政策显著促进未来产业企业进入，并通过突破式技术集聚、风险投资流入和人才集聚发挥作用；还讨论了政策辐射范围和地区异质性。",
        "design": "城市面板数据；主估计使用双重机器学习，传统 DID 作为稳健性检验；结果变量是未来产业企业进入。",
        "what_to_read": "重点看它如何定义 AI 试验区政策、未来产业企业进入、机制变量，以及 DML 与 DID 的关系。",
        "caveat": "DML 是估计器，不是识别假设本身；仍要看政策选择性和前趋势处理。"
    },
    {
        "id": "zhong_ding_lin_wei_2025",
        "group": "ai_policy",
        "title": "人工智能应用与企业客户配置多元化：基于人工智能创新应用先导区的准自然实验",
        "authors": "钟娟、丁怡帆、林子昂、魏彦杰，2025",
        "pdf": "06_china_ai_policy/Zhong_Ding_Lin_Wei_AI_Pilot_Customer_Diversification_FEM_2025.pdf",
        "question": "人工智能创新应用先导区是否改善企业客户配置结构？",
        "conclusion": "AI 应用先导区提升企业客户配置多元化，机制涉及产品质量优势提升和信息约束缓解；对中小企业、竞争激烈行业等更明显。",
        "design": "以人工智能创新应用先导区为准自然实验，使用多时点 DID 和 PSM-DID。",
        "what_to_read": "重点看 AI 应用政策如何通过客户获取、信息摩擦和市场连接影响企业行为。",
        "caveat": "它主要研究存量企业客户结构，不是创业进入本身。"
    },
    {
        "id": "zhou_wang_shi_2025",
        "group": "ai_policy",
        "title": "人工智能创新应用先导区设立对产业链韧性提升的影响",
        "authors": "周十同、王晓丹、石玉堂，2025",
        "pdf": "06_china_ai_policy/ZhouShitong_WangXiaodan_ShiYutang_AI_Pilot_Industrial_Chain_Resilience_KJJB_2025.pdf",
        "question": "人工智能创新应用先导区是否提升产业链韧性？",
        "conclusion": "文章研究 AI 先导区对产业链韧性的影响，结论方向是先导区能提升产业链韧性。",
        "design": "标题和摘要信息显示使用双重机器学习；具体变量与机制需读 PDF 核验。",
        "what_to_read": "用于了解国内 AI 应用政策文献如何将政策效果扩展到产业链协同和韧性。",
        "caveat": "不直接研究创业进入，适合作背景而非核心创业文献。"
    },
    {
        "id": "xie_luo_tan_2025",
        "group": "ai_policy",
        "title": "AI Pilot Zones and ESG",
        "authors": "Xie, Luo & Tan，2025",
        "pdf": "06_china_ai_policy/Xie_Luo_Tan_AI_Pilot_Zones_ESG_2025.pdf",
        "question": "AI pilot zones 是否影响企业 ESG 表现或相关企业行为？",
        "conclusion": "该文把 AI 试验区政策和企业 ESG/治理类结果联系起来，说明 AI 政策文献已不局限于技术创新或企业进入。",
        "design": "AI pilot zones 准自然实验；具体模型以 PDF 为准。",
        "what_to_read": "适合作为 AI 政策影响企业非创业结果的背景文献。",
        "caveat": "与创业进入距离较远，读摘要和机制即可。"
    },
    {
        "id": "guerzoni_raiteri_2015",
        "group": "ai_policy",
        "title": "Demand-Side vs. Supply-Side Technology Policies: Hidden Treatment and New Empirical Evidence on the Policy Mix",
        "authors": "Guerzoni & Raiteri，2015",
        "pdf": "05_demand_side_scenario_policy/Guerzoni_Raiteri_Demand_vs_Supply_Side_Technology_Policies_2015.pdf",
        "question": "需求侧技术政策与供给侧技术政策在创新促进上有何不同？",
        "conclusion": "需求侧政策，尤其创新性公共采购等工具，可以显著影响创新，不应被视为供给侧补贴的附属物。",
        "design": "企业层面创新政策评估，强调政策组合和 hidden treatment。",
        "what_to_read": "用来理解政府需求、采购、应用场景这类政策为何可能影响企业进入和创新。",
        "caveat": "它不直接研究 AI，也不直接研究创业进入。"
    },
    {
        "id": "monteiro_hlacs_boechat_oecd_2024",
        "group": "ai_policy",
        "title": "Public Procurement and Public Sector Innovation",
        "authors": "Monteiro, Hlacs & Boechat / OECD，2024",
        "pdf": "05_demand_side_scenario_policy/Monteiro_Hlacs_Boechat_Public_Procurement_Public_Sector_Innovation_OECD_2024.pdf",
        "question": "公共采购如何促进公共部门创新？",
        "conclusion": "公共采购可以通过需求定义、试点、采购设计和政府客户角色促进创新扩散。",
        "design": "OECD 政策报告，偏政策框架和案例整理。",
        "what_to_read": "适合理解公共需求、场景开放和采购机制的政策语言。",
        "caveat": "不是因果识别论文，不能当作核心实证证据。"
    },
    {
        "id": "raiteri_2015",
        "group": "ai_policy",
        "title": "A Time to Nourish? Evaluating the Impact of Public Procurement on Technological Generality through Patent Data",
        "authors": "Raiteri，2015/2018",
        "pdf": "05_demand_side_scenario_policy/Raiteri_A_Time_To_Nourish_Public_Procurement_Technological_Generality_2015WP.pdf",
        "question": "公共采购是否通过需求拉动和认证效应影响技术创新？",
        "conclusion": "公共采购不仅提供需求，也可能通过认证和背书机制影响创新方向和技术通用性。",
        "design": "使用专利数据评估公共采购影响；本地版本为工作论文。",
        "what_to_read": "重点看 demand pull 与 certification 两个机制。",
        "caveat": "结果变量是技术创新，不是创业进入。"
    },
    {
        "id": "westermann_klassen_2025",
        "group": "ai_policy",
        "title": "Breaking Tech Monopolies: Public Procurement and SME Innovation",
        "authors": "Westermann & Klassen，2025",
        "pdf": "05_demand_side_scenario_policy/Westermann_Klassen_Breaking_Tech_Monopolies_Public_Procurement_SME_Innovation_2025.pdf",
        "question": "公共采购能否帮助中小企业创新并突破大企业技术垄断？",
        "conclusion": "该文关注公共采购设计与中小企业创新机会，适合理解小企业如何响应政府需求。",
        "design": "具体设计需读 PDF 核验。",
        "what_to_read": "用于补充“公共需求如何影响年轻企业/中小企业”的文献链。",
        "caveat": "不是 AI 政策论文，但与场景政策和创业机会有关。"
    },
    {
        "id": "vanwinden_carvalho_2019",
        "group": "ai_policy",
        "title": "Intermediation in Public Procurement of Innovation: Startup-in-Residence",
        "authors": "van Winden & Carvalho，2019",
        "pdf": "05_demand_side_scenario_policy/vanWinden_Carvalho_Startup_in_Residence_Intermediation_2019.pdf",
        "question": "Startup-in-Residence 如何连接城市挑战和初创企业？",
        "conclusion": "中介机制能把政府需求翻译为创业机会，并通过信任、匹配、试点和采购转换连接初创企业。",
        "design": "阿姆斯特丹 Startup-in-Residence 项目案例研究。",
        "what_to_read": "重点看 intermediation、urban challenges、startup participation 这几个概念。",
        "caveat": "案例研究外部有效性有限。"
    },
    {
        "id": "bracht_mahieu_vanhaverbeke_2024",
        "group": "one_person",
        "title": "The Signaling Value of Legal Form in Entrepreneurial Debt Financing",
        "authors": "Bracht, Mahieu & Vanhaverbeke，2024",
        "pdf": "03_legal_form_opc/Bracht_Mahieu_Vanhaverbeke_Legal_Form_Debt_Financing_JBV_2024.pdf",
        "question": "创业企业的法律形式是否会向债权人传递风险信号？",
        "conclusion": "低资本有限责任法律形式可能被债权人视为风险信号，进而影响债务融资可得性。",
        "design": "利用德国低资本要求 mini-LLC 制度背景，结合企业行政与调查数据。",
        "what_to_read": "这是理解“法律形式不是中性标签”的关键文献。",
        "caveat": "不是一人公司专文，但对单一股东/低资本 LLC 的经济含义很重要。"
    },
    {
        "id": "chen_yitong_2024",
        "group": "one_person",
        "title": "一人公司中举证责任倒置规则的存废与演进",
        "authors": "陈怡彤等，2024",
        "pdf": "03_legal_form_opc/ChenYitong_etal_一人公司中举证责任倒置规则的存废与演进_2024.pdf",
        "question": "一人公司中股东财产独立举证责任倒置规则应如何存废和演进？",
        "conclusion": "围绕一人公司财产混同风险和债权人保护，讨论举证责任倒置规则的必要性、边界和新法下的调整。",
        "design": "法教义学与规范分析。",
        "what_to_read": "读它可以理解一人公司为什么承担比普通多股东公司更敏感的财产独立问题。",
        "caveat": "不是实证论文，主要提供法律机制。"
    },
    {
        "id": "edmark_gordon_2013",
        "group": "one_person",
        "title": "The Choice of Organizational Form by Closely-Held Firms in Sweden",
        "authors": "Edmark & Gordon，2013",
        "pdf": "03_legal_form_opc/Edmark_Gordon_Choice_Organizational_Form_Sweden_2012WP.pdf",
        "question": "closely-held firms 为什么选择公司制或非公司制组织形式？",
        "conclusion": "组织形式选择受到税收、有限责任、外部融资、最低资本和法律成本共同影响。",
        "design": "瑞典企业主和企业微观数据；比较税与非税因素。",
        "what_to_read": "这是理解组织形式选择经济学的核心入门。",
        "caveat": "制度背景是瑞典，不能直接外推到中国一人公司。"
    },
    {
        "id": "gordon_mackiemason_1994",
        "group": "one_person",
        "title": "Tax Distortions to the Choice of Organizational Form",
        "authors": "Gordon & MacKie-Mason，1994",
        "pdf": "03_legal_form_opc/Gordon_MacKieMason_Tax_Distortions_Organizational_Form_EconWPA_1994.pdf",
        "question": "税制如何扭曲企业组织形式选择？",
        "conclusion": "不同组织形式面临的税负差异会系统性影响企业选择公司制还是非公司制。",
        "design": "组织形式选择的税收经济学分析。",
        "what_to_read": "用来提醒自己：法律形式选择不只由责任和治理决定，也受税制影响。",
        "caveat": "年代较早，作为理论背景读。"
    },
    {
        "id": "guo_wu_2024",
        "group": "one_person",
        "title": "新公司法视域下一人公司财产独立证明",
        "authors": "郭泽泽、吴嘉悦，2024",
        "pdf": "03_legal_form_opc/GuoZeze_WuJiayue_新公司法视域下一人公司财产独立证明_2024.pdf",
        "question": "新公司法下，一人公司或只有一个股东的公司如何证明财产独立？",
        "conclusion": "围绕财产独立证明的标准、责任边界和债权人保护展开，强调一人公司仍有严格责任约束。",
        "design": "法教义学与新法解释。",
        "what_to_read": "读它可以理解 2024 新公司法之后一人公司不是完全放松。",
        "caveat": "需结合正式法条和司法案例核验。"
    },
    {
        "id": "li_huan_2023",
        "group": "one_person",
        "title": "一人公司的立法演进与司法驱动",
        "authors": "李欢，2023",
        "pdf": "03_legal_form_opc/Li_Huan_One_Member_Company_Legislative_Evolution_Judicial_Drive_2023.pdf",
        "question": "中国一人公司制度如何在立法和司法实践中演进？",
        "conclusion": "一人公司制度从严格限制逐步走向一般化，但司法上仍围绕财产独立、人格混同和债权人保护形成约束。",
        "design": "中国公司法制度史与司法实践分析。",
        "what_to_read": "这是中文一人公司文献的首读入口。",
        "caveat": "正式引用前需核验期刊信息和页码。"
    },
    {
        "id": "qu_xiaotong_2024",
        "group": "one_person",
        "title": "公司法人格否认规则的适用泛化及其限缩",
        "authors": "曲晓彤，2024",
        "pdf": "03_legal_form_opc/QuXiaotong_公司法人格否认规则的适用泛化及其限缩_2024.pdf",
        "question": "公司法人格否认规则是否被过度适用，如何限缩？",
        "conclusion": "讨论人格否认规则的边界，避免因保护债权人而过度击穿公司独立人格。",
        "design": "法教义学和案例/规范分析。",
        "what_to_read": "用于理解一人公司相关责任规则不能无限扩大。",
        "caveat": "不是一人公司专文，但与单一股东公司的责任边界相关。"
    },
    {
        "id": "rattaphan_lertnuwat_2016",
        "group": "one_person",
        "title": "Creditors' Rights in Single Member Companies",
        "authors": "Rattaphan & Lertnuwat，2016",
        "pdf": "03_legal_form_opc/Rattaphan_Lertnuwat_Creditors_Rights_Single_Member_Companies_2016.pdf",
        "question": "单一成员公司中债权人权利应如何保护？",
        "conclusion": "单一股东控制会提高财产混同和有限责任滥用风险，因此需要更明确的债权人保护机制。",
        "design": "比较法/公司法规范研究。",
        "what_to_read": "作为英文单一成员公司法学背景读。",
        "caveat": "具体法域和中国法不完全一致。"
    },
    {
        "id": "smith_miller_2023",
        "group": "one_person",
        "title": "Taxing Business Owner-Managers and Legal Form",
        "authors": "Smith & Miller，2023",
        "pdf": "03_legal_form_opc/Smith_Miller_Taxing_Business_Owner_Managers_Legal_Form_2023.pdf",
        "question": "企业所有者经理人的税收待遇如何影响法律形式选择？",
        "conclusion": "owner-manager 的税制安排会影响小企业法律形式和收入组织方式。",
        "design": "税收与组织形式研究。",
        "what_to_read": "用于补充小企业主法律形式选择的税制维度。",
        "caveat": "与一人公司只有间接关系。"
    },
    {
        "id": "becht_mayer_wagner_2008",
        "group": "one_person",
        "title": "Where Do Firms Incorporate?",
        "authors": "Becht, Mayer & Wagner，2008",
        "pdf": "07_background_lower_priority/Becht_Mayer_Wagner_Where_Do_Firms_Incorporate_2008.pdf",
        "question": "企业为何在特定司法辖区注册成立？",
        "conclusion": "公司注册地选择受法律环境、公司法竞争、税制和制度成本影响。",
        "design": "公司注册地/法域选择研究。",
        "what_to_read": "用于理解法律形式和注册地是企业制度选择的一部分。",
        "caveat": "不是一人公司研究，作为组织形式背景。"
    },
    {
        "id": "braun_eidenmuller_engert_hornuf_2013",
        "group": "one_person",
        "title": "Does Charter Competition Foster Entrepreneurship? A Difference-in-Difference Approach to European Company Law Reforms",
        "authors": "Braun, Eidenmüller, Engert & Hornuf，2013",
        "pdf": "04_entry_deregulation_company_law/Braun_Eidenmuller_Engert_Hornuf_Charter_Competition_Entrepreneurship_2013.pdf",
        "question": "公司法竞争和公司法改革是否促进创业？",
        "conclusion": "欧洲公司法改革和低成本有限责任形式可能影响创业和注册选择。",
        "design": "欧洲公司法改革的 DID 研究。",
        "what_to_read": "作为法律形式改革如何影响创业的桥接文献。",
        "caveat": "不是一人公司专文。"
    },
    {
        "id": "cai_ai_cofounder_2025",
        "group": "ai_tech",
        "title": "AI as “Co-founder”: GenAI for Entrepreneurship",
        "authors": "Cai et al.，2025",
        "pdf": "02_genai_solo_entry/Cai_etal_AI_as_Cofounder_GenAI_Entrepreneurship_arXiv.pdf",
        "question": "ChatGPT 发布后，GenAI 是否促进中国新企业进入，并改变企业规模和团队结构？",
        "conclusion": "GenAI 促进小企业进入，增量企业注册资本更小、股东数更少、创始团队更小，效应在潜在 AI 应用行业、融资需求弱和首次创业者中更强。",
        "design": "以 2022 年 11 月 ChatGPT 发布为冲击，使用中国企业注册数据和 AI 暴露差异。",
        "what_to_read": "这是 AI 技术对创业影响的最核心近邻。",
        "caveat": "需区分全国技术冲击和地方政策冲击。"
    },
    {
        "id": "generative_ai_solo_entrepreneurship",
        "group": "ai_tech",
        "title": "Generative AI Fuels Solo Entrepreneurship, but Teams Still Lead at the Top",
        "authors": "Kim et al. / working paper",
        "pdf": "02_genai_solo_entry/Generative_AI_Fuels_Solo_Entrepreneurship.pdf",
        "question": "生成式 AI 是否促进个人创业？个人创业项目的质量表现如何？",
        "conclusion": "GenAI 降低 solo entry 门槛，个人创业增加；但高质量项目仍常由团队主导。",
        "design": "平台上线项目数据，围绕 ChatGPT 发布前后进行 DID/事件研究。",
        "what_to_read": "重点看 solo entry 和质量分化。",
        "caveat": "平台创业不等于工商注册创业。"
    },
    {
        "id": "ai_as_cofounder_duplicate",
        "group": "ai_tech",
        "title": "AI as Co-founder: GenAI for Entrepreneurship",
        "authors": "工作稿副本 / 版本待核",
        "pdf": "02_genai_solo_entry/AI_as_Cofounder_GenAI_for_Entrepreneurship.pdf",
        "question": "同样围绕 GenAI 是否作为创业共同创始人发挥作用。",
        "conclusion": "本地文件名显示与 Cai et al. 主题高度重合，可能是同一文献的不同版本或重复保存。",
        "design": "需打开 PDF 核对版本。",
        "what_to_read": "如果与 Cai et al. 重复，可只保留版本更新的一份。",
        "caveat": "这篇先按重复/待核处理，不建议作为独立阅读任务。"
    },
    {
        "id": "azoulay_krieger_nagaraj_2024",
        "group": "ai_tech",
        "title": "Old Moats, New Models",
        "authors": "Azoulay, Krieger & Nagaraj，2024",
        "pdf": "02_genai_solo_entry/Azoulay_Krieger_Nagaraj_Old_Moats_New_Models_NBER_2024.pdf",
        "question": "新模型或 AI 技术如何改变创业机会和既有企业护城河？",
        "conclusion": "该文从创业生态和技术机会角度讨论新 AI 模型对进入壁垒、竞争优势和创业机会的影响。",
        "design": "NBER 工作论文；具体实证结构需读 PDF 核验。",
        "what_to_read": "作为 AI 改变创业机会结构的背景文献。",
        "caveat": "不一定直接给出 firm entry 的因果估计。"
    },
    {
        "id": "gallacher_ai_exposure",
        "group": "ai_tech",
        "title": "Firm Entry and AI Exposure in US Industries",
        "authors": "Gallacher",
        "pdf": "02_genai_solo_entry/Gallacher_Firm_Entry_AI_Exposure_US_Industries.pdf",
        "question": "行业 AI 暴露是否影响美国行业层面的 firm entry？",
        "conclusion": "该文从行业 AI 暴露角度研究 AI 对企业进入的影响，是技术暴露 × 创业进入的直接近邻。",
        "design": "行业层面 AI exposure 与 firm entry 的实证研究。",
        "what_to_read": "读它可学习如何构造 AI 暴露和行业进入的交互。",
        "caveat": "美国行业层面证据，和中国注册制度不同。"
    },
    {
        "id": "ardagna_lusardi_2009",
        "group": "entry_background",
        "title": "Heterogeneity in the Effect of Regulation on Entrepreneurship and Entry Size",
        "authors": "Ardagna & Lusardi，2009",
        "pdf": "04_entry_deregulation_company_law/Ardagna_Lusardi_Heterogeneity_Regulation_Entrepreneurship_NBER_2009.pdf",
        "question": "规制对不同人群创业和进入规模的影响是否异质？",
        "conclusion": "创业规制影响并非平均作用，不同群体、行业和进入规模可能有不同反应。",
        "design": "NBER 工作论文；具体数据需读 PDF。",
        "what_to_read": "作为创业规制异质性的背景。",
        "caveat": "不是 AI 或一人公司文献。"
    },
    {
        "id": "bacher_fagereng_ring_wold_2025",
        "group": "entry_background",
        "title": "Regulating Entrepreneurship: Capital Requirements and Firm Creation",
        "authors": "Bacher, Fagereng, Ring & Wold，2025",
        "pdf": "04_entry_deregulation_company_law/Bacher_Fagereng_Ring_Wold_Regulating_Entrepreneurship_Capital_Requirements_2025.pdf",
        "question": "最低资本要求如何影响创业和企业创建？",
        "conclusion": "资本要求会影响进入门槛、创业者选择和新企业结构。",
        "design": "资本要求改革相关实证研究；具体法域和数据需读 PDF。",
        "what_to_read": "用于理解资本约束如何筛选创业者。",
        "caveat": "制度外推需谨慎。"
    },
    {
        "id": "barwick_chen_li_zhang_2025",
        "group": "entry_background",
        "title": "Entry Deregulation, Market Turnover, and Efficiency: China's Business Registration Reform",
        "authors": "Barwick, Chen, Li & Zhang，2025",
        "pdf": "04_entry_deregulation_company_law/Barwick_Chen_Li_Zhang_Entry_Deregulation_China_Business_Registration_Reform_2025.pdf",
        "question": "中国商事登记改革如何影响企业进入、退出、市场更替和效率？",
        "conclusion": "登记改革促进市场更替并影响配置效率，是中国进入规制改革的核心近邻。",
        "design": "中国商事登记改革准自然实验。",
        "what_to_read": "理解中国注册制度改革如何被实证识别。",
        "caveat": "研究注册改革，不研究 AI。"
    },
    {
        "id": "branstetter_lima_taylor_venancio_2010",
        "group": "entry_background",
        "title": "Do Entry Regulations Deter Entrepreneurship and Job Creation? Evidence from Recent Reforms in Portugal",
        "authors": "Branstetter, Lima, Taylor & Venâncio，2010/2014",
        "pdf": "04_entry_deregulation_company_law/Branstetter_Lima_Taylor_Venancio_Entry_Regulations_Portugal_NBER_2010.pdf",
        "question": "葡萄牙进入规制改革是否促进创业和就业创造？",
        "conclusion": "放松进入规制提升企业创建和就业，但进入增量往往偏向更小、更边际化的企业。",
        "design": "葡萄牙改革准自然实验，匹配雇主-雇员数据。",
        "what_to_read": "作为登记便利化释放小企业进入的经典文献。",
        "caveat": "不是公司组织形式文献。"
    },
    {
        "id": "bruhn_2011",
        "group": "entry_background",
        "title": "License to Sell: The Effect of Business Registration Reform on Entrepreneurial Activity in Mexico",
        "authors": "Bruhn，2011",
        "pdf": "04_entry_deregulation_company_law/Bruhn_License_To_Sell_Business_Registration_Reform_Mexico_2011.pdf",
        "question": "墨西哥企业登记改革是否提升创业活动？",
        "conclusion": "一站式登记改革提高注册企业数量和工资就业，但不一定大规模推动存量非正规主体转正。",
        "design": "墨西哥各市改革实施差异的 DID。",
        "what_to_read": "理解注册改革的真实效果通常不是政策想象的那么全能。",
        "caveat": "与 AI 和一人公司无直接关系。"
    },
    {
        "id": "cheng_ding_liu_2024",
        "group": "entry_background",
        "title": "Entry Deregulation and Minimum Capital Requirements in China",
        "authors": "Cheng, Ding & Liu，2024",
        "pdf": "04_entry_deregulation_company_law/Cheng_Ding_Liu_Entry_Deregulation_Minimum_Capital_China_2024.pdf",
        "question": "取消最低实缴资本要求是放松进入门槛，还是移除了有价值的质量筛选？",
        "conclusion": "该文研究中国最低资本改革对进入、就业、企业组成和市场效率的影响，并关注 single-shareholder firm 相关异质性。",
        "design": "中国城市-年月层面 staggered DID / event study。",
        "what_to_read": "这是公司法/资本要求改革和 single-shareholder 异质性的关键背景。",
        "caveat": "研究的是上一轮资本制度改革，不是 2024 新公司法。"
    },
    {
        "id": "cui_wei_rc_reform",
        "group": "entry_background",
        "title": "Unleashing Mass Entrepreneurship: Evidence from China's Registered Capital Reform",
        "authors": "Cui & Wei",
        "pdf": "04_entry_deregulation_company_law/Cui_Wei_Unleashing_Mass_Entrepreneurship_China_RC_Reform.pdf",
        "question": "中国注册资本制度改革是否释放大众创业？",
        "conclusion": "该文聚焦注册资本改革对创业进入的影响。",
        "design": "中国注册资本改革实证研究；具体设定需读 PDF。",
        "what_to_read": "作为中国注册资本改革文献补充。",
        "caveat": "需核验发表状态和模型细节。"
    },
    {
        "id": "djankov_2000",
        "group": "entry_background",
        "title": "The Regulation of Entry",
        "authors": "Djankov, La Porta, Lopez-de-Silanes & Shleifer，2000/2002",
        "pdf": "04_entry_deregulation_company_law/Djankov_LaPorta_LopezDeSilanes_Shleifer_Regulation_of_Entry_NBER_2000.pdf",
        "question": "各国企业进入规制与腐败、非正规经济和市场效率有何关系？",
        "conclusion": "更重的进入规制通常与更多腐败、更高非正规经济和更差市场结果相关。",
        "design": "跨国进入规制测度和比较。",
        "what_to_read": "进入规制文献的经典起点。",
        "caveat": "宏观跨国证据，不能直接回答微观创业组织形式。"
    },
    {
        "id": "kaplan_piedra_seira_2011",
        "group": "entry_background",
        "title": "Entry Regulation and Business Startups: Evidence from Mexico",
        "authors": "Kaplan, Piedra & Seira，2011",
        "pdf": "04_entry_deregulation_company_law/Kaplan_Piedra_Seira_Entry_Regulation_Business_Startups_Mexico_2011.pdf",
        "question": "降低企业开办程序和成本是否促进新企业创建？",
        "conclusion": "墨西哥登记改革提供了进入规制影响创业启动的证据。",
        "design": "墨西哥地区改革差异实证。",
        "what_to_read": "与 Bruhn 搭配读，理解同一类改革的不同估计。",
        "caveat": "和 AI 技术或一人公司无直接关系。"
    },
    {
        "id": "klapper_laeven_rajan_2004",
        "group": "entry_background",
        "title": "Entry Regulation as a Barrier to Entrepreneurship",
        "authors": "Klapper, Laeven & Rajan，2004/2006",
        "pdf": "04_entry_deregulation_company_law/Klapper_Laeven_Rajan_Entry_Regulation_Barrier_Entrepreneurship_NBER_2004.pdf",
        "question": "进入规制是否尤其压制天然进入率高的行业？",
        "conclusion": "进入规制对天然进入率高行业的抑制更明显，说明制度摩擦和行业进入倾向存在交互作用。",
        "design": "跨国-行业数据，行业自然进入倾向 × 国家进入规制。",
        "what_to_read": "方法上适合理解行业暴露和制度变量如何交互。",
        "caveat": "不是 AI 文献。"
    },
    {
        "id": "demel_mckenzie_woodruff_2012",
        "group": "entry_background",
        "title": "The Demand for, and Consequences of, Formalization among Informal Firms in Sri Lanka",
        "authors": "De Mel, McKenzie & Woodruff，2012",
        "pdf": "07_background_lower_priority/DeMel_McKenzie_Woodruff_Formalization_Sri_Lanka_NBER_2012.pdf",
        "question": "非正规企业是否愿意正规化，正规化后有什么后果？",
        "conclusion": "正规化政策的效果有限且异质，降低注册成本不一定自动让大量非正规企业转正。",
        "design": "斯里兰卡非正规企业实地实验/政策实验。",
        "what_to_read": "作为形式化和注册政策效果的背景。",
        "caveat": "不是新设公司进入，也不是中国语境。"
    },
    {
        "id": "mckenzie_sakho_2010",
        "group": "entry_background",
        "title": "Does It Pay Firms to Register for Taxes?",
        "authors": "McKenzie & Sakho，2010",
        "pdf": "07_background_lower_priority/McKenzie_Sakho_Does_It_Pay_Register_Taxes_2010.pdf",
        "question": "企业正规注册和纳税是否带来净收益？",
        "conclusion": "正规化收益高度异质，部分企业受益，部分企业可能只承担成本。",
        "design": "发展中国家企业正规化和税务注册研究。",
        "what_to_read": "用于理解企业是否选择正式注册的成本收益权衡。",
        "caveat": "不是 AI 或一人公司文献。"
    },
    {
        "id": "roth_santanna_bilinski_poe_2023",
        "group": "identification",
        "title": "What's Trending in Difference-in-Differences? A Synthesis of the Recent Econometrics Literature",
        "authors": "Roth, Sant'Anna, Bilinski & Poe，2023",
        "pdf": "08_identification_policy_shocks/Roth_SantAnna_Bilinski_Poe_Whats_Trending_DiD_JE_2023.pdf",
        "question": "近年 DID 文献到底解决了哪些问题，应用研究者该如何选择估计器和诊断？",
        "conclusion": "文章把新 DID 文献整理为多期/错位处理、平行趋势偏离、推断问题三条线，并给应用研究者提供实操建议。",
        "design": "Journal of Econometrics 综述；不是一个实证应用，而是方法文献地图。",
        "what_to_read": "先读它的分类框架，用来决定我们应该引用哪些 DID/DDD 方法文献，而不是盲目堆估计器。",
        "caveat": "综述不能替代具体识别；它告诉我们该检查什么，不直接证明我们的设计成立。"
    },
    {
        "id": "callaway_santanna_2021",
        "group": "identification",
        "title": "Difference-in-Differences with Multiple Time Periods",
        "authors": "Callaway & Sant'Anna，2021",
        "pdf": "08_identification_policy_shocks/Callaway_SantAnna_DiD_Multiple_Time_Periods_JE_2021.pdf",
        "question": "处理时点错位、多期面板、处理效应异质时，DID 应该估计什么？",
        "conclusion": "提出 group-time ATT 框架和聚合方式，避免传统 TWFE 在异质处理效应下混合出难解释的加权平均。",
        "design": "多期 staggered DID 方法论文；支持条件平行趋势、逆概率加权、回归和 doubly robust 估计。",
        "what_to_read": "重点看 group-time ATT、动态聚合和事件研究图如何构造。",
        "caveat": "适合政策时点错位；如果我们的处理本身不干净，估计器也救不了识别。"
    },
    {
        "id": "sun_abraham_2021",
        "group": "identification",
        "title": "Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects",
        "authors": "Sun & Abraham，2021",
        "pdf": "08_identification_policy_shocks/Sun_Abraham_Dynamic_Treatment_Effects_Event_Studies_JE_2021.pdf",
        "question": "错位处理时，传统 TWFE event-study 的 lead/lag 系数能否解释为动态效应？",
        "conclusion": "传统 event-study 系数会被其他时期处理效应污染，甚至制造虚假的 pre-trend；文章提出 interaction-weighted 替代估计。",
        "design": "事件研究和错位处理 DID 方法论文。",
        "what_to_read": "用来约束我们画政策事件研究图时不能只跑传统 leads/lags TWFE。",
        "caveat": "它解决动态效应估计污染，不解决政策选择性本身。"
    },
    {
        "id": "goodman_bacon_2021",
        "group": "identification",
        "title": "Difference-in-Differences with Variation in Treatment Timing",
        "authors": "Goodman-Bacon，2021",
        "pdf": "08_identification_policy_shocks/GoodmanBacon_DiD_Variation_Treatment_Timing_NBER_2018.pdf",
        "question": "有不同处理时点时，双向固定效应 DID 到底在比较哪些组？",
        "conclusion": "传统 TWFE DID 等于多个 2x2 DID 的加权平均；已处理组也可能充当控制组，处理效应异质时权重会带来偏误。",
        "design": "DID 分解方法论文；本地 PDF 为 NBER 工作论文版本。",
        "what_to_read": "帮助我们理解为什么不能简单把所有 AI 政策城市塞进一个 TWFE。",
        "caveat": "它是诊断和解释框架，不是最终估计器。"
    },
    {
        "id": "dechaisemartin_dhaultfoeuille_2020",
        "group": "identification",
        "title": "Two-Way Fixed Effects Estimators with Heterogeneous Treatment Effects",
        "authors": "de Chaisemartin & D'Haultfoeuille，2020",
        "pdf": "08_identification_policy_shocks/DeChaisemartin_DHaultfoeuille_TWFE_Heterogeneous_Treatment_Effects_AER_2020.pdf",
        "question": "TWFE 在处理效应异质时为什么可能给出负权重甚至反号结果？",
        "conclusion": "TWFE 可能估计带负权重的组-期处理效应加权和，导致系数方向和真实平均效应方向不一致。",
        "design": "TWFE 权重与替代估计器方法论文。",
        "what_to_read": "用于解释为什么我们不能把“系数有脉搏”直接等同于清晰政策效应。",
        "caveat": "读时重点放在直觉和诊断，不必深陷全部证明。"
    },
    {
        "id": "borusyak_jaravel_spiess_2024",
        "group": "identification",
        "title": "Revisiting Event Study Designs: Robust and Efficient Estimation",
        "authors": "Borusyak, Jaravel & Spiess，2024",
        "pdf": "08_identification_policy_shocks/Borusyak_Jaravel_Spiess_Revisiting_Event_Study_Designs_REStud_2024.pdf",
        "question": "错位处理事件研究中，怎样用未处理潜在结果插补来估计动态效应？",
        "conclusion": "提出 imputation 型 event-study 估计器，可在处理效应异质时更稳健，并支持部分 DDD 和非二元处理扩展。",
        "design": "Review of Economic Studies 方法论文；本地 PDF 为 arXiv/ungated 版本。",
        "what_to_read": "如果我们最后做 staggered event-study，这篇是很强的估计器候选。",
        "caveat": "它仍要求可辩护的未处理潜在结果模型和平行趋势条件。"
    },
    {
        "id": "athey_imbens_2018",
        "group": "identification",
        "title": "Design-based Analysis in Difference-in-Differences Settings with Staggered Adoption",
        "authors": "Athey & Imbens，2018/2022",
        "pdf": "08_identification_policy_shocks/Athey_Imbens_Design_Based_DiD_Staggered_Adoption_NBER_2018.pdf",
        "question": "如果从设计视角看 staggered adoption，估计和推断应该怎样依赖政策采用过程？",
        "conclusion": "文章强调处理时点分配过程本身的设计含义，提醒研究者不要只把错位处理当作普通面板回归问题。",
        "design": "设计型 staggered adoption DID 方法论文；本地 PDF 为 NBER 工作论文。",
        "what_to_read": "用于思考 AI 场景政策采用时点是否可被当作足够外生。",
        "caveat": "如果地方政策推出明显内生，这篇反而会提醒我们识别很难。"
    },
    {
        "id": "rambachan_roth_2023",
        "group": "identification",
        "title": "A More Credible Approach to Parallel Trends",
        "authors": "Rambachan & Roth，2023",
        "pdf": "08_identification_policy_shocks/Rambachan_Roth_More_Credible_Parallel_Trends_REStud_2023.pdf",
        "question": "平行趋势不必完全成立时，能否用敏感性分析给出更可信的 DID 结论？",
        "conclusion": "提出 HonestDiD 式的部分识别/稳健推断框架，用预趋势偏离约束来评估结果对平行趋势违背的敏感性。",
        "design": "DID 平行趋势敏感性分析方法论文。",
        "what_to_read": "如果我们的 pre-trend 不完美，这篇能帮助报告“需要多强的违背才会推翻结论”。",
        "caveat": "它不能把脏设计洗干净，只能诚实报告结论对假设的依赖。"
    },
    {
        "id": "roth_2022_pretest",
        "group": "identification",
        "title": "Pretest with Caution: Event-Study Estimates after Testing for Parallel Trends",
        "authors": "Roth，2022",
        "pdf": "08_identification_policy_shocks/Roth_Pretest_With_Caution_AERI_2022.pdf",
        "question": "先检验 pre-trend，不显著就继续做 DID，这个做法可靠吗？",
        "conclusion": "pre-trend 检验可能低功效；以通过预检验为条件继续估计，会扭曲点估计和置信区间覆盖。",
        "design": "AER Insights 方法论文。",
        "what_to_read": "用来约束我们不能说“pre 系数不显著，所以平行趋势成立”。",
        "caveat": "它强调诊断的局限，不是否定所有事件研究图。"
    },
    {
        "id": "olden_moen_2022",
        "group": "identification",
        "title": "The Triple Difference Estimator",
        "authors": "Olden & Møen，2022",
        "pdf": "08_identification_policy_shocks/Olden_Moen_Triple_Difference_Estimator_EJ_2022.pdf",
        "question": "DDD 的识别假设到底是什么，它是否只是两个 DID 的差？",
        "conclusion": "DDD 不要求两个 DID 各自无偏，而要求两组 DID 的偏误相同；因此关键是假设第三重差分吸收了共同偏误。",
        "design": "Triple difference 方法论文。",
        "what_to_read": "这是我们解释“政策乱流被第三重差分吸收”的核心方法文献。",
        "caveat": "DDD 不是魔法；第三重对照必须真的承载同类偏误。"
    },
    {
        "id": "goldsmithpinkham_sorkin_swift_2020",
        "group": "identification",
        "title": "Bartik Instruments: What, When, Why, and How",
        "authors": "Goldsmith-Pinkham, Sorkin & Swift，2020",
        "pdf": "08_identification_policy_shocks/GoldsmithPinkham_Sorkin_Swift_Bartik_Instruments_AER_2020.pdf",
        "question": "Bartik/shift-share 工具变量到底靠 shares 外生，还是靠 shocks 外生？",
        "conclusion": "典型 Bartik 设计常常依赖初始份额外生；文章提供权重分解和诊断，要求研究者解释识别来自哪些暴露份额。",
        "design": "AER 方法论文；本地 PDF 为 NBER 工作论文。",
        "what_to_read": "用于理解“行业 AI 暴露 × 政策/制度冲击”这类暴露强度设计的识别责任。",
        "caveat": "我们未必做 IV，但它对暴露份额外生性很有警示意义。"
    },
    {
        "id": "borusyak_hull_jaravel_2022_shiftshare",
        "group": "identification",
        "title": "Quasi-Experimental Shift-Share Research Designs",
        "authors": "Borusyak, Hull & Jaravel，2022",
        "pdf": "08_identification_policy_shocks/Borusyak_Hull_Jaravel_Quasi_Experimental_Shift_Share_REStud_2022.pdf",
        "question": "shift-share 设计能否从 shocks 外生而不是 shares 外生获得识别？",
        "conclusion": "文章给出 shock-level 识别框架，说明 shift-share 估计可以等价为冲击层面回归，并提出 shock-level 诊断。",
        "design": "Review of Economic Studies 方法论文；本地 PDF 为 arXiv 版本。",
        "what_to_read": "如果我们构造 AI 暴露强度或政策剂量，这篇能帮我们区分识别来自暴露份额还是政策冲击。",
        "caveat": "我们的政策 shock 数量可能很少，不能机械套大 shock 数量的设定。"
    },
    {
        "id": "borusyak_hull_jaravel_2024_practical",
        "group": "identification",
        "title": "A Practical Guide to Shift-Share Instruments",
        "authors": "Borusyak, Hull & Jaravel，2024/2025",
        "pdf": "08_identification_policy_shocks/Borusyak_Hull_Jaravel_Practical_Guide_Shift_Share_NBER_2024.pdf",
        "question": "应用研究中如何判断 shift-share 工具变量或暴露设计是否可信？",
        "conclusion": "文章把 shift-share 设计拆成 shares-based 和 shocks-based 两条识别路径，并给出检查清单。",
        "design": "JEP/NBER 方法指南；本地 PDF 为 NBER 工作论文。",
        "what_to_read": "作为前一篇的实用版，适合快速判断我们的暴露强度 DID 能否说清楚。",
        "caveat": "它主要讲 IV 型 shift-share；对我们更像方法借鉴。"
    },
    {
        "id": "bertrand_duflo_mullainathan_2004",
        "group": "identification",
        "title": "How Much Should We Trust Differences-in-Differences Estimates?",
        "authors": "Bertrand, Duflo & Mullainathan，2004",
        "pdf": "08_identification_policy_shocks/Bertrand_Duflo_Mullainathan_Trust_DiD_QJE_2004.pdf",
        "question": "多期 DID 中如果忽略序列相关，标准误会有多严重的问题？",
        "conclusion": "大量 placebo law 会被错误估计为显著，说明 DID 推断必须处理序列相关和聚类问题。",
        "design": "QJE 经典方法论文；使用 placebo laws 展示标准误问题。",
        "what_to_read": "给我们的小样本/多期月度数据一个基本提醒：显著性不能只看常规 OLS 标准误。",
        "caveat": "它是推断问题，不直接解决处理组少和政策污染。"
    },
    {
        "id": "conley_taber_2005",
        "group": "identification",
        "title": "Inference with Difference-in-Differences with a Small Number of Policy Changes",
        "authors": "Conley & Taber，2005/2011",
        "pdf": "08_identification_policy_shocks/Conley_Taber_Inference_DiD_Small_Number_Policy_Changes_NBER_2005.pdf",
        "question": "当政策变化数量很少时，DID 推断应如何处理？",
        "conclusion": "传统大样本聚类推断在少数政策变化场景下不可靠，文章提出利用未处理组残差分布进行推断的方法。",
        "design": "少政策变化 DID 推断方法论文；本地 PDF 为 NBER 技术工作论文。",
        "what_to_read": "对我们区县/城市处理组可能很少的设定非常相关。",
        "caveat": "方法有额外同质性和可交换性假设，不能无脑套。"
    },
    {
        "id": "mackinnon_webb_2018",
        "group": "identification",
        "title": "The Wild Bootstrap for Few (Treated) Clusters",
        "authors": "MacKinnon & Webb，2018",
        "pdf": "08_identification_policy_shocks/MacKinnon_Webb_Wild_Bootstrap_Few_Treated_Clusters_2018.pdf",
        "question": "处理簇很少时，wild cluster bootstrap 是否仍然可靠？",
        "conclusion": "处理簇很少时常规 wild bootstrap 也可能失败；文章讨论 subcluster wild bootstrap 等替代思路。",
        "design": "Econometrics Journal 推断方法论文；本地 PDF 为工作论文版本。",
        "what_to_read": "用于判断我们所谓 wild cluster bootstrap 稳健性到底能不能撑住。",
        "caveat": "如果处理区/城市极少，任何显著性都要降格解释。"
    },
]


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def group_label(group_id: str) -> str:
    return dict(GROUPS)[group_id]


def zotero_links() -> dict:
    if not ZOTERO_MAP.exists():
        return {}
    return json.loads(ZOTERO_MAP.read_text(encoding="utf-8"))


CSS = """
:root{--bg:#f6f8fb;--paper:#fff;--ink:#1f2937;--muted:#64748b;--line:#d9e2ec;--navy:#1f4e79;--blue:#2e75b6;--pale:#eef6ff;--warn:#fff7ed;--good:#ecfdf5}
*{box-sizing:border-box}body{margin:0;color:var(--ink);background:var(--bg);font-family:Arial,"PingFang SC","Microsoft YaHei",sans-serif;line-height:1.65}
a{color:var(--blue);text-decoration:none}a:hover{text-decoration:underline}.page{max-width:1240px;margin:0 auto;padding:28px 24px 64px}
header{background:var(--navy);color:#fff;border-radius:10px;padding:30px 34px;margin-bottom:20px;box-shadow:0 14px 34px rgba(31,78,121,.18)}
header h1{margin:0 0 12px;font-size:30px;line-height:1.25;letter-spacing:0}header p{margin:7px 0;color:#dbeafe;font-size:15px}
.meta{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}.pill{display:inline-flex;align-items:center;border:1px solid rgba(255,255,255,.25);border-radius:999px;padding:4px 11px;color:#f8fafc;background:rgba(255,255,255,.08);font-size:13px}
.toc{position:sticky;top:0;z-index:5;display:flex;flex-wrap:wrap;gap:8px;padding:12px 0;margin-bottom:12px;background:linear-gradient(to bottom,var(--bg),rgba(246,248,251,.94));border-bottom:1px solid var(--line)}
.toc a{color:var(--navy);background:#fff;border:1px solid var(--line);border-radius:999px;padding:5px 10px;font-size:13px}
section{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:24px 28px;margin:18px 0;box-shadow:0 8px 22px rgba(15,23,42,.04)}
h2{margin:0 0 16px;color:var(--navy);font-size:24px;line-height:1.32}h3{margin:26px 0 10px;color:#173f62;font-size:19px;line-height:1.35}
.lead{font-size:17px;color:#243447;margin-top:0}.note{border-left:4px solid var(--blue);background:var(--pale);padding:12px 14px;border-radius:6px;margin:12px 0}
.warn{border-left:4px solid #f59e0b;background:var(--warn);padding:12px 14px;border-radius:6px;margin:12px 0}.good{border-left:4px solid #10b981;background:var(--good);padding:12px 14px;border-radius:6px;margin:12px 0}
table{width:100%;border-collapse:collapse;margin:14px 0;font-size:14px}th,td{border:1px solid var(--line);padding:9px 10px;vertical-align:top}th{background:#f1f5f9;color:#173f62;text-align:left;font-weight:700}tr:nth-child(even)td{background:#fbfdff}
.small{color:var(--muted);font-size:13px}.tight li{margin:4px 0}.card{border:1px solid var(--line);border-radius:8px;padding:14px 16px;background:#fff;margin:12px 0}
@media(max-width:860px){.page{padding:16px 12px 40px}header{padding:22px 20px}header h1{font-size:24px}section{padding:18px 16px}table{font-size:13px}th,td{padding:7px}}
"""


def paper_page(paper: dict) -> str:
    zmap = zotero_links()
    zot = zmap.get(paper["id"])
    pdf_link = PDF_CARD_PREFIX + paper["pdf"]
    zotero_nav = ""
    zotero_note = ""
    primary_pdf_href = pdf_link
    primary_pdf_label = "打开 PDF"
    if zot:
        primary_pdf_href = zot["zotero_open_pdf"]
        primary_pdf_label = "打开 PDF（Zotero）"
        zotero_nav = f'<a href="{esc(pdf_link)}">本地 PDF</a><a href="{esc(zot["zotero_select"])}">Zotero 定位条目</a>'
        zotero_note = f"""
    <div class="good">
      <strong>Zotero 联动：</strong>
      <a href="{esc(zot["zotero_open_pdf"])}">打开 Zotero PDF</a>
      · <a href="{esc(zot["zotero_select"])}">定位 Zotero 条目</a>
      <br><span class="small">Zotero item key: {esc(zot["zotero_item_key"])}；attachment key: {esc(zot["attachment_key"])}</span>
    </div>
"""
    rows = [
        ("研究问题", paper["question"]),
        ("研究结论", paper["conclusion"]),
        ("数据 / 方法 / 设计", paper["design"]),
        ("阅读时重点看什么", paper["what_to_read"]),
        ("注意事项", paper["caveat"]),
    ]
    row_html = "\n".join(
        f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in rows
    )
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(paper["title"])}</title>
  <style>{CSS}</style>
</head>
<body>
<div class="page">
  <header>
    <h1>{esc(paper["title"])}</h1>
    <p>{esc(paper["authors"])}</p>
    <div class="meta">
      <span class="pill">{esc(group_label(paper["group"]))}</span>
      <span class="pill">单篇文献卡片</span>
    </div>
  </header>
  <nav class="toc">
    <a href="../T15_OPC_AI场景政策_文献梳理_20260703.html">返回总览</a>
    <a href="{esc(primary_pdf_href)}">{esc(primary_pdf_label)}</a>
    {zotero_nav}
  </nav>
  <section>
    <h2>这篇论文研究了什么</h2>
    <table>{row_html}</table>
    {zotero_note}
    <div class="note">
      <strong>本地 PDF：</strong><a href="{esc(pdf_link)}">{esc(paper["pdf"])}</a>
    </div>
    <p class="small">这是一张工作型读书卡。正式引用前，请回到 PDF 核对摘要、变量、样本、识别设计、页码、DOI 和发表状态。</p>
  </section>
</div>
</body>
</html>
"""


def index_page() -> str:
    zmap = zotero_links()
    toc = "\n".join(f'<a href="#{gid}">{esc(label)}</a>' for gid, label in GROUPS)
    group_counts = {gid: sum(1 for p in PAPERS if p["group"] == gid) for gid, _ in GROUPS}
    sections = []
    for gid, label in GROUPS:
        papers = [p for p in PAPERS if p["group"] == gid]
        rows = []
        for p in papers:
            card_link = f"T15_lit_cards_20260703/{p['id']}.html"
            pdf_link = PDF_INDEX_PREFIX + p["pdf"]
            zot = zmap.get(p["id"])
            if zot:
                pdf_cell = (
                    f'<a href="{esc(card_link)}">详情页</a>'
                    f'<br><a href="{esc(zot["zotero_open_pdf"])}">PDF</a>'
                    f'<br><a href="{esc(pdf_link)}">本地PDF</a>'
                )
            else:
                pdf_cell = (
                    f'<a href="{esc(card_link)}">详情页</a>'
                    f'<br><a href="{esc(pdf_link)}">PDF</a>'
                )
            rows.append(
                "<tr>"
                f"<td><a href=\"{esc(card_link)}\"><strong>{esc(p['title'])}</strong></a><br><span class=\"small\">{esc(p['authors'])}</span></td>"
                f"<td>{esc(p['question'])}</td>"
                f"<td>{esc(p['conclusion'])}</td>"
                f"<td>{pdf_cell}</td>"
                "</tr>"
            )
        sections.append(f"""
  <section id="{gid}">
    <h2>{esc(label)}</h2>
    <p class="small">本组共 {len(papers)} 篇。总览表只列研究问题和主要结论；点击论文名进入单篇详情页。</p>
    <table>
      <thead>
        <tr>
          <th style="width:26%">论文名</th>
          <th style="width:30%">研究问题</th>
          <th>研究结论</th>
          <th style="width:10%">链接</th>
        </tr>
      </thead>
      <tbody>
        {''.join(rows)}
      </tbody>
    </table>
  </section>
""")
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{len(PAPERS)} 篇文献卡片库：AI 政策、一人公司、AI 技术、进入规制与识别策略</title>
  <style>{CSS}</style>
</head>
<body>
<div class="page">
  <header>
    <h1>{len(PAPERS)} 篇文献卡片库：先总览，再逐篇挑读</h1>
    <p>每组先给总览表：论文名、研究问题、研究结论。每篇论文另有独立详情页，便于主人挑感兴趣的读。</p>
    <p>版本：2026-07-03。基于本地 T15 当前主线文献库整理。</p>
    <div class="meta">
      <span class="pill">总计：{len(PAPERS)} 篇/份</span>
      <span class="pill">AI 政策：{group_counts['ai_policy']} 篇</span>
      <span class="pill">一人公司：{group_counts['one_person']} 篇</span>
      <span class="pill">AI 技术创业：{group_counts['ai_tech']} 篇</span>
      <span class="pill">进入规制背景：{group_counts['entry_background']} 篇</span>
      <span class="pill">识别策略：{group_counts['identification']} 篇</span>
      <span class="pill">Zotero 已匹配：{len(zmap)} 篇</span>
    </div>
  </header>
  <nav class="toc">{toc}</nav>
  <section>
    <h2>读法</h2>
    <p class="lead">这版不把文献强行拧成一个论文设计，只回答“这些文献各自研究了什么”。</p>
    <ol class="tight">
      <li>先看每组总览表，快速筛选感兴趣的论文。</li>
      <li>点论文名进入单篇详情页，看研究问题、结论、方法和阅读重点。</li>
      <li>真正要引用或细读时，再从详情页打开本地 PDF 核验。</li>
    </ol>
    <div class="warn">注意：部分工作论文和中文论文的正式发表信息仍需逐篇核对；卡片是读文献导航，不是最终参考文献表。</div>
    <div class="good">
      <strong>XMind 工作流：</strong>
      <a href="{esc(XMIND_OVERVIEW)}">打开五组总览 XMind</a>
      · <a href="{esc(XMIND_README)}">查看 XMind 使用说明</a>
      <br><span class="small">总览图用于快速选文献；单篇 XMind 文件用于深读时补变量、识别、机制和可引用页码。</span>
    </div>
  </section>
  {''.join(sections)}
</div>
</body>
</html>
"""


def main() -> None:
    CARD_DIR.mkdir(parents=True, exist_ok=True)
    for paper in PAPERS:
        (CARD_DIR / f"{paper['id']}.html").write_text(paper_page(paper), encoding="utf-8")
    INDEX.write_text(index_page(), encoding="utf-8")
    print(f"wrote {INDEX}")
    print(f"wrote {len(PAPERS)} cards to {CARD_DIR}")


if __name__ == "__main__":
    main()
