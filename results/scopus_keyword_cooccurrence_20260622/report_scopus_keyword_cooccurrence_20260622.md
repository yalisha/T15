# Scopus 关键词共现与统计报告

生成时间：2026-06-22 07:20:54

输入文件：`/Users/mac/computerscience/23实证选题探索/T15/bib/export_e98d0c62-d3ba-4d58-8745-d9940c4e4dca_2026-06-21T225808.975439675.csv`

输出目录：`/Users/mac/computerscience/23实证选题探索/T15/results/scopus_keyword_cooccurrence_20260622`

分析口径：全池

## 口径

- 语料：Scopus CSV 单份导出，过滤后共 12,027 条记录；原始 CSV 共 12,027 条记录。
- 来源过滤：全池。
- 年份范围：2025 - 2026。
- 作者关键词覆盖：11,730 条，占 97.5%。
- Index Keywords 覆盖：4,058 条，占 33.7%。
- 共现网络：以作者关键词为主，补入每篇前 18 个 Index Keywords；每篇最多保留 30 个合并关键词，去掉少量明显通用/方法/医学索引噪声词。
- 注意：本报告只做关键词层面的结构识别，没有替代题名/摘要人工判读，也不等于可投稿选题结论。

## 快速结论

- 文献池不是一个窄主题池，而是由 Finance Research Letters 等期刊主导的宽口径 Scopus 导出；因此关键词网络更适合用来识别拥挤主题和候选方向，而不是直接定题。
- 作者关键词最高频是 `artificial intelligence`，说明主题重心应先从作者自报关键词判断，再用 Index Keywords 辅助补全。
- 共现网络前几组大社区主要落在：AI、算法与数字技术、疫情、健康冲击与宏观后果、供应链、运营与韧性、平台、电子商务与线上行为、混合主题，需结合题名/摘要再判读。
- 如果下一步要为 AJG3 管理学期刊筛方向，建议优先用 `community_summary.csv` 和 `source_keyword_focus.csv` 找“硬 X + 成熟 Y”的交叉点，再回到题名/摘要做人工判读。

## 基础统计

- 记录数：12,027
- 来源期刊/会议数：30
- 文献类型数：12
- 作者关键词唯一规范项：28,810
- Index Keywords 唯一规范项：18,757
- 合并关键词唯一规范项：39,543
- 每篇作者关键词均值/中位数：5.15 / 5.00
- 每篇合并关键词均值/中位数：9.71 / 5.00

## Top Sources

| source | count | share |
| --- | --- | --- |
| Finance Research Letters | 3196 | 26.6% |
| Journal of Medical Internet Research | 2188 | 18.2% |
| International Review of Economics and Finance | 1673 | 13.9% |
| International Review of Financial Analysis | 1053 | 8.8% |
| Technological Forecasting and Social Change | 768 | 6.4% |
| Emerging Markets Finance and Trade | 699 | 5.8% |
| Technovation | 352 | 2.9% |
| Internet Research | 248 | 2.1% |
| Asia Pacific Journal of Management | 221 | 1.8% |
| Information and Management | 220 | 1.8% |
| Decision Support Systems | 211 | 1.8% |
| Thunderbird International Business Review | 177 | 1.5% |

## 年份分布

| year | count | share |
| --- | --- | --- |
| 2025 | 7958 | 66.2% |
| 2026 | 4069 | 33.8% |

## 高频作者关键词

| keyword | count | share |
| --- | --- | --- |
| artificial intelligence | 789 | 6.6% |
| digital transformation | 360 | 3.0% |
| machine learning | 344 | 2.9% |
| digital health | 325 | 2.7% |
| financing constraints | 310 | 2.6% |
| green innovation | 248 | 2.1% |
| large language models | 234 | 1.9% |
| social media | 211 | 1.8% |
| china | 205 | 1.7% |
| corporate governance | 176 | 1.5% |
| esg performance | 175 | 1.5% |
| mhealth | 170 | 1.4% |
| esg | 166 | 1.4% |
| innovation | 156 | 1.3% |
| digital finance | 142 | 1.2% |
| mental health | 132 | 1.1% |
| mobile health | 132 | 1.1% |
| deep learning | 130 | 1.1% |

## 高频合并关键词

| keyword | count | share |
| --- | --- | --- |
| artificial intelligence | 1100 | 9.1% |
| digital health | 540 | 4.5% |
| china | 531 | 4.4% |
| machine learning | 454 | 3.8% |
| telemedicine | 449 | 3.7% |
| digital transformation | 408 | 3.4% |
| innovation | 377 | 3.1% |
| social media | 370 | 3.1% |
| internet | 338 | 2.8% |
| financing constraints | 313 | 2.6% |
| large language models | 278 | 2.3% |
| covid-19 | 277 | 2.3% |
| green innovation | 264 | 2.2% |
| sustainable development | 257 | 2.1% |
| qualitative research | 239 | 2.0% |
| mental health | 237 | 2.0% |
| deep learning | 222 | 1.8% |
| depression | 219 | 1.8% |

## 高频关键词共现对

| keyword_1 | keyword_2 | count | cosine |
| --- | --- | --- | --- |
| digital health | telemedicine | 190 | 0.385863 |
| artificial intelligence | large language models | 165 | 0.298377 |
| covid-19 | sars-cov-2 | 150 | 0.735878 |
| artificial intelligence | machine learning | 139 | 0.196694 |
| telehealth | telemedicine | 130 | 0.465099 |
| artificial intelligence | generative artificial intelligence | 116 | 0.262891 |
| language | large language models | 104 | 0.536839 |
| artificial intelligence | digital health | 99 | 0.128452 |
| depression | mental health | 98 | 0.43016 |
| anxiety | depression | 94 | 0.534929 |
| mhealth | mobile health | 92 | 0.598514 |
| covid-19 | pandemics | 90 | 0.56074 |
| deep learning | machine learning | 89 | 0.28034 |
| mhealth | telemedicine | 86 | 0.303353 |
| pandemics | sars-cov-2 | 85 | 0.719667 |
| electronic health record | electronic health records | 85 | 0.627875 |
| covid-19 | telemedicine | 84 | 0.238186 |
| mhealth | mobile applications | 84 | 0.453108 |

## 共现网络社区

| community | n | interpretation | top_keywords |
| --- | --- | --- | --- |
| 1 | 43 | AI、算法与数字技术 | artificial intelligence; machine learning; large language models; deep learning; health care; generative artificial intelligence; electronic health record; language; natural language processing; electronic health records; learning systems; health care delivery; performance; chatgpt; clinical practice; risk assessment; health care system; algorithm |
| 2 | 41 | 疫情、健康冲击与宏观后果 | digital health; telemedicine; mental health; depression; mobile applications; randomized controlled trial; mhealth; digital technology; telehealth; quality of life; anxiety; mobile health; mobile phone; exercise; ehealth; behavior change; conceptual framework; virtual reality |
| 3 | 35 | 供应链、运营与韧性 | china; digital transformation; innovation; financing constraints; green innovation; sustainable development; esg performance; sustainability; technology adoption; cognition; investments; aged 80 and over; supply chain; technological development; observational study; knowledge; carbon emissions; technological innovation |
| 4 | 25 | 平台、电子商务与线上行为 | social media; internet; covid-19; qualitative research; united states; sars-cov-2; psychology; medical information; content analysis; health literacy; interpersonal communication; information processing; pandemics; chronic disease; thematic analysis; public health; qualitative analysis; communication |
| 5 | 8 | 混合主题，需结合题名/摘要再判读 | scoping review; embase; medline; cochrane library; cinahl; prisma; preferred reporting items for systematic reviews and meta-analyses; data extraction |
| 6 | 2 | 平台、电子商务与线上行为 | sales; e-commerce |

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
