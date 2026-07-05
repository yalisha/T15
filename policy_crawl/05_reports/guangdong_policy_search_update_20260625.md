# Guangdong scenario-open policy search update, 2026-06-25

## Bottom line

Guangdong is under-cleaned, not policy-scarce. Current local clean table has 8 Guangdong clean events, but live search found several official or quasi-official events that can likely lift Guangdong far above Chuanyu once attachments are parsed.

Immediate upgrade path:

- Shenzhen city-level missing batches can add at least 3 clean/near-clean rows: City+AI batch 2, batch 3, batch 5.
- Shenzhen district/special-zone sources add more: Longgang batch 1/2, Qianhai batch 1/2, Futian/Meilin, Luohu, Baoan.
- Guangzhou/Haizhu/Tianhe/health-sector events are larger but require platform/attachment extraction before treatment coding.
- Huizhou now has a city-level 2026 first AI scenario demand list with 38 scenarios, but the full list still needs official attachment or page extraction.

Do not directly combine city-level Shenzhen with district-level Shenzhen treatment in the same row. Use city-level shocks as common Shenzhen shocks, and district/park lists as within-city treated variation.

## Strong candidates found

| Status | Province | City | District/park | Level | Event | Date/month | Count | Evidence | Coding note |
|---|---|---:|---|---|---|---|---:|---|---|
| clean-ready | Guangdong | Shenzhen |  | city | "城市+AI"应用场景清单第二批 | 2023-10 | 15 | Shenzhen MIIT page includes full HTML table | Earlier than all current clean events; should be added after row extraction. |
| clean-ready | Guangdong | Shenzhen |  | city | "城市+AI"应用场景清单第三批 | 2024-03 | 32 | Shenzhen MIIT official page with DOC attachment; official news says 32 scenes | Add after DOC extraction. |
| clean-ready | Guangdong | Shenzhen |  | city | "城市+AI"应用场景清单第五批 | 2025-12 | 50 | Shenzhen MIIT/SZ gov official PDF, "政务领域50个场景" | Add as city-level event; separate from 2026政务第一批. |
| clean-ready after xlsx | Guangdong | Shenzhen | Longgang | district | 龙岗区第一批"城市+AI"应用场景清单 | 2024-07 | 40 | Longgang official article says first 40 list was released with action plan; attachment found in search | Need retrieve xlsx or original action-plan attachment. |
| needs_attachment | Guangdong | Shenzhen | Longgang | district | 龙岗区第二批"城市+AI"应用场景清单 | 2025-09 | 424 | Longgang AI/robotics office page gives 21 fields and item counts | Very large; need full list/attachment before clean. |
| clean-ready after docx | Guangdong | Shenzhen | Qianhai | park/special zone | 前海2026年首批应用场景需求 | 2026-02 | 31 | Qianhai official page with DOCX attachment | Broader "应用场景", not all explicitly AI; keep separate if strict AI. |
| clean-ready after xlsx | Guangdong | Shenzhen | Qianhai | park/special zone | 前海2026年第二批应用场景 | 2026-02 | 20 | Qianhai official page with XLSX attachment | Broader smart scenarios; code carefully. |
| needs_platform_scrape | Guangdong | Guangzhou | Haizhu | district/platform | 海珠区人工智能场景交易平台首批场景订单 | 2026-05 | 49 | Haizhu/Pazhou official page, first orders >13m yuan | Grade 4 candidate if order names/budgets scraped from platform. |
| needs_attachment | Guangdong | Guangzhou |  | city/SOE | 广州首批市属国企人工智能应用场景 | 2025-08 | 60 | Guangzhou FDRC reply and news confirm 16 SOEs/60 open scenes | Need full list; city-level/SOE demand, not district. |
| needs_list | Guangdong | Guangzhou | health sector | city/department | 广州卫生健康AI场景需求清单 | 2026-06 | 242 demand / 514 application scenes | Guangzhou health commission/GZ gov pages | Too late for post window, but high-quality sector event. |
| needs_attachment | Guangdong | Shenzhen | Baoan | district | 宝安"宝景创享"机会清单/能力清单 | 2025-11 | 500+ total; 288 gov-led; 220 enterprise | Shenzhen FDRC page | Needs actual list. Very strong, but do not clean from summary alone. |
| needs_full_list | Guangdong | Shenzhen | Futian/Meilin | street/district | 福田梅林首批24个"AI+城市治理"创新场景 | 2025-02 | 24 | Futian official page | Official page names examples, but not all 24 items; attachment/list needed. |
| needs_full_list | Guangdong | Shenzhen | Luohu | district | 罗湖2026第一批场景创新清单 | 2026-01/02 | 41 | Luohu official page says first innovation opportunity list released | Broad innovation list; need classify AI subset. |
| needs_attachment | Guangdong | Huizhou |  | city | 惠州2026年首批人工智能场景需求清单 | 2026-05 | 38 | Huizhou gov/search result and multiple reports | Need official full list; post window short. |
| edge_candidate | Guangdong | Shenzhen |  | city/industry platform | 国家人工智能应用中试基地移动终端方向"揭榜挂帅"项目 | 2026-05 | 26 | Shenzhen MIIT page; 11 intelligent terminal + 15 smart manufacturing projects | Posted on official site but initiated by Unicom/industry base; use cautiously. |

## Evidence links

- Shenzhen City+AI batch 2: https://gxj.sz.gov.cn/gkmlpt/content/10/10912/post_10912409.html
- Shenzhen City+AI batch 3: https://gxj.sz.gov.cn/xxgk/xxgkml/qt/tzgg/content/post_11207329.html
- Shenzhen City+AI batch 5: https://gxj.sz.gov.cn/xxgk/xxgkml/qt/tzgg/content/post_12533836.html
- Longgang batch 1/2 evidence: https://www.lg.gov.cn/lgjqrs/gkmlpt/content/12/12398/post_12398482.html
- Qianhai first batch: https://qh.sz.gov.cn/gkmlpt/content/12/12636/post_12636462.html
- Qianhai second batch: https://qh.sz.gov.cn/sygnan/lssj/content/post_12657166.html
- Baoan 500+ scenes: https://fgw.sz.gov.cn/ztzl/qtztzl/szscjmyjjfzzhfwpt/xwdt/cyfz/content/post_12549920.html
- Haizhu AI scenario platform: https://www.haizhu.gov.cn/gzhzpzhlw/gkmlpt/content/10/10808/post_10808827.html
- Guangzhou FDRC AI scenario reply: https://fgw.gz.gov.cn/gkmlpt/content/10/10384/post_10384618.html
- Guangzhou health AI scenes: https://wjw.gz.gov.cn/xxgk/zfxxgkml/zfxxgkml/gzdt/content/post_10847220.html
- Futian 24 AI governance scenes: https://www.szft.gov.cn/xxgk/ztbd/zzzq/ftdt/content/post_12049144.html
- Shenzhen national AI pilot base/mobile-terminal challenge list: https://gxj.sz.gov.cn/xxgk/xxgkml/qt/tzgg/content/post_12772395.html

## Implication

If using Guangdong as the main sample, the next cleaning task should prioritize:

1. Add Shenzhen City+AI batch 2/3/5 as city-level events.
2. Extract Longgang first batch xlsx and find Longgang second batch full list.
3. Scrape Qianhai first/second attachments, but mark them as broader scenario-open unless AI terms are explicit.
4. Scrape Baoan/Haizhu platforms only after the Shenzhen rows are safely added.

Expected after conservative cleaning:

- Guangdong clean events can move from 8 to about 13-15 quickly.
- With Longgang second, Qianhai, Haizhu platform, Baoan and Guangzhou SOE/health lists, Guangdong can plausibly exceed 20-25 clean or high-quality candidate events.
- For OPC outcome, Guangdong remains more promising than Chuanyu because scenario events are richer and software/AI firm denominator is larger, but citywide Shenzhen shocks must be handled as common shocks rather than district treatment.
