# Scopus 关键词共现与统计报告

生成时间：2026-06-22 07:20:53

输入文件：`/Users/mac/computerscience/23实证选题探索/T15/bib/export_e98d0c62-d3ba-4d58-8745-d9940c4e4dca_2026-06-21T225808.975439675.csv`

输出目录：`/Users/mac/computerscience/23实证选题探索/T15/results/scopus_keyword_cooccurrence_20260622/target_management_finance_subset`

分析口径：管理/金融/IS/创新目标来源子样本

## 口径

- 语料：Scopus CSV 单份导出，过滤后共 9,119 条记录；原始 CSV 共 12,027 条记录。
- 来源过滤：管理/金融/IS/创新目标来源子样本。
- 年份范围：2025 - 2026。
- 作者关键词覆盖：8,970 条，占 98.4%。
- Index Keywords 覆盖：1,553 条，占 17.0%。
- 共现网络：以作者关键词为主，补入每篇前 18 个 Index Keywords；每篇最多保留 30 个合并关键词，去掉少量明显通用/方法/医学索引噪声词。
- 注意：本报告只做关键词层面的结构识别，没有替代题名/摘要人工判读，也不等于可投稿选题结论。

## 快速结论

- 文献池不是一个窄主题池，而是由 Finance Research Letters 等期刊主导的宽口径 Scopus 导出；因此关键词网络更适合用来识别拥挤主题和候选方向，而不是直接定题。
- 作者关键词最高频是 `digital transformation`，说明主题重心应先从作者自报关键词判断，再用 Index Keywords 辅助补全。
- 共现网络前几组大社区主要落在：创新、技术采纳与创业、AI、算法与数字技术、ESG、绿色转型与可持续、供应链、运营与韧性。
- 如果下一步要为 AJG3 管理学期刊筛方向，建议优先用 `community_summary.csv` 和 `source_keyword_focus.csv` 找“硬 X + 成熟 Y”的交叉点，再回到题名/摘要做人工判读。

## 基础统计

- 记录数：9,119
- 来源期刊/会议数：15
- 文献类型数：7
- 作者关键词唯一规范项：20,684
- Index Keywords 唯一规范项：10,004
- 合并关键词唯一规范项：26,418
- 每篇作者关键词均值/中位数：4.53 / 4.00
- 每篇合并关键词均值/中位数：6.50 / 5.00

## Top Sources

| source | count | share |
| --- | --- | --- |
| Finance Research Letters | 3196 | 35.0% |
| International Review of Economics and Finance | 1673 | 18.3% |
| International Review of Financial Analysis | 1053 | 11.5% |
| Technological Forecasting and Social Change | 768 | 8.4% |
| Emerging Markets Finance and Trade | 699 | 7.7% |
| Technovation | 352 | 3.9% |
| Internet Research | 248 | 2.7% |
| Asia Pacific Journal of Management | 221 | 2.4% |
| Information and Management | 220 | 2.4% |
| Decision Support Systems | 211 | 2.3% |
| International Business Review | 170 | 1.9% |
| Industry and Innovation | 120 | 1.3% |

## 年份分布

| year | count | share |
| --- | --- | --- |
| 2025 | 5943 | 65.2% |
| 2026 | 3176 | 34.8% |

## 高频作者关键词

| keyword | count | share |
| --- | --- | --- |
| digital transformation | 343 | 3.8% |
| artificial intelligence | 334 | 3.7% |
| financing constraints | 309 | 3.4% |
| green innovation | 242 | 2.7% |
| corporate governance | 174 | 1.9% |
| esg performance | 172 | 1.9% |
| china | 168 | 1.8% |
| esg | 164 | 1.8% |
| innovation | 143 | 1.6% |
| digital finance | 142 | 1.6% |
| digital economy | 125 | 1.4% |
| machine learning | 121 | 1.3% |
| green finance | 113 | 1.2% |
| information asymmetry | 109 | 1.2% |
| sustainability | 102 | 1.1% |
| fintech | 101 | 1.1% |
| climate risk | 91 | 1.0% |
| corporate social responsibility | 89 | 1.0% |

## 高频合并关键词

| keyword | count | share |
| --- | --- | --- |
| artificial intelligence | 499 | 5.5% |
| digital transformation | 369 | 4.0% |
| innovation | 362 | 4.0% |
| financing constraints | 312 | 3.4% |
| china | 302 | 3.3% |
| green innovation | 258 | 2.8% |
| sustainable development | 233 | 2.6% |
| corporate governance | 175 | 1.9% |
| esg performance | 172 | 1.9% |
| esg | 164 | 1.8% |
| sustainability | 160 | 1.8% |
| machine learning | 151 | 1.7% |
| technology adoption | 144 | 1.6% |
| digital finance | 142 | 1.6% |
| digital economy | 132 | 1.4% |
| information asymmetry | 121 | 1.3% |
| green finance | 113 | 1.2% |
| investments | 112 | 1.2% |

## 高频关键词共现对

| keyword_1 | keyword_2 | count | cosine |
| --- | --- | --- | --- |
| china | innovation | 59 | 0.178441 |
| sustainability | sustainable development | 50 | 0.25896 |
| artificial intelligence | sustainable development | 41 | 0.120242 |
| innovation | technological development | 40 | 0.21237 |
| artificial intelligence | innovation | 39 | 0.091761 |
| artificial intelligence | china | 38 | 0.097888 |
| innovation | sustainability | 37 | 0.15374 |
| innovation | sustainable development | 37 | 0.1274 |
| innovation | technology adoption | 35 | 0.153297 |
| artificial intelligence | technology adoption | 35 | 0.130568 |
| artificial intelligence | generative artificial intelligence | 35 | 0.183382 |
| learning systems | machine learning | 33 | 0.346697 |
| supply chain | supply chain management | 32 | 0.411782 |
| sustainable development | sustainable development goals | 31 | 0.257922 |
| social media | social networking online | 29 | 0.414964 |
| financing constraints | green innovation | 28 | 0.098689 |
| artificial intelligence | investments | 28 | 0.11844 |
| digital transformation | innovation | 28 | 0.076611 |

## 共现网络社区

| community | n | interpretation | top_keywords |
| --- | --- | --- | --- |
| 1 | 56 | 创新、技术采纳与创业 | digital transformation; financing constraints; china; green innovation; corporate governance; esg performance; esg; digital finance; digital economy; information asymmetry; green finance; fintech; climate change; corporate social responsibility; total factor productivity; climate risk; carbon emissions; corporate innovation |
| 2 | 29 | AI、算法与数字技术 | artificial intelligence; machine learning; social media; generative artificial intelligence; deep learning; large language models; uncertainty; learning systems; risk management; decision support systems; employment; data mining; social networking online; health care; textual analysis; decision theory; asset pricing; moderating effect |
| 3 | 24 | ESG、绿色转型与可持续 | sustainable development; sustainability; investments; performance; commerce; economic and social effects; emerging markets; economics; sustainable development goals; economic growth; covid-19; public policy; circular economy; ecosystems; information management; financial markets; digital platforms; governance |
| 4 | 23 | 创新、技术采纳与创业 | innovation; technological development; technological innovation; competition; knowledge management; engineering research; patents and inventions; small and medium-sized enterprises; knowledge transfer; technological forecasting; knowledge; spillover effect; decentralized finance; investment; entrepreneurship; united states; finance; mixed method |
| 5 | 23 | 供应链、运营与韧性 | technology adoption; supply chain; dynamic capabilities; sales; digital technologies; blockchain; manufacturing; supply chain management; supply chain resilience; digitization; e-commerce; cryptocurrency; digitalization; metaverse; information and communication technology; efficiency; consumption behavior; consumer behavior |
| 6 | 3 | ESG、绿色转型与可持续 | green bonds; environmental performance; sustainable finance |
| 7 | 2 | 混合主题，需结合题名/摘要再判读 | investor sentiment; investor attention |

## 文件说明

- `tables/source_title_counts.csv`：来源期刊/会议频数。
- `tables/year_counts.csv`：年份频数。
- `tables/document_type_counts.csv`：文献类型频数。
- `tables/keyword_counts_author.csv`：作者关键词频数。
- `tables/keyword_counts_index.csv`：Index Keywords 频数。
- `tables/keyword_counts_combined.csv`：合并关键词频数。
- `tables/source_keyword_focus.csv`：Top 来源内的高频关键词，适合筛“哪些期刊在做什么”。
- `tables/keyword_source_matrix_top.csv`：Top 来源 x Top 关键词矩阵。
- `tables/keyword_year_matrix_top.csv`：Top 关键词按年份分布。
- `network/combined_keyword_nodes.csv`：合并关键词网络节点。
- `network/combined_keyword_edges.csv`：合并关键词网络边。
- `network/combined_keyword_network.graphml`：可导入 Gephi / Cytoscape 的网络文件。
- `network/community_summary.csv`：网络社区摘要。
- `charts/*.svg`：可直接浏览的统计图和网络图。

## 下一步建议

1. 先看 `source_keyword_focus.csv`，按期刊把关键词分开；这比全池 Top 词更接近“AJG3/导师资源期刊分别在做什么”。
2. 再看 `community_summary.csv`，挑出有硬 X 潜力的社区；不要从 `digital transformation`、`artificial intelligence` 这类拥挤大词本身定题。
3. 对候选社区追加题名/摘要抽样，尤其查 X 是否是制度、平台规则、监管、真实采纳或行政事件，Y 是否是成熟管理学 outcome。
