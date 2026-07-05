# Download Log Current Mainline 2026-07-02

## Scope

整理 `/Users/mac/computerscience/23实证选题探索/T15/bib`，建立当前主线工作库：

`/Users/mac/computerscience/23实证选题探索/T15/bib/当前主线_文献库_20260702`

## Actions

- Created categorized current-mainline library.
- Copied verified existing PDFs from prior T15 literature folders.
- Downloaded additional PDFs only from official, OA, university repository, RePEc/EconWPA, journal-hosted, or publisher-indexed paths.
- Removed command-line downloads that turned out to be HTML challenge/landing pages.

## Saved

### Legal form / OPC

- `Bracht_Mahieu_Vanhaverbeke_Legal_Form_Debt_Financing_JBV_2024.pdf`
  - source: Utrecht University repository, ScienceDirect OA article file.
  - status: SAVED, verified PDF, 27 pages.

- `Edmark_Gordon_Choice_Organizational_Form_Sweden_2012WP.pdf`
  - source: Swedish Entrepreneurship Forum working paper PDF linked by S-WoPEc.
  - status: SAVED, verified PDF, 28 pages.

- `Gordon_MacKieMason_Tax_Distortions_Organizational_Form_EconWPA_1994.pdf`
  - source: EconWPA / University Library of Munich.
  - status: SAVED, verified PDF.

### Demand-side / procurement / scenario policy

- `Guerzoni_Raiteri_Demand_vs_Supply_Side_Technology_Policies_2015.pdf`
  - source: University of Turin repository.
  - status: SAVED, verified PDF, 49 pages.

- `Raiteri_A_Time_To_Nourish_Public_Procurement_Technological_Generality_2015WP.pdf`
  - source: GREThA working paper via RePEc/EconPapers.
  - status: SAVED, verified PDF, 44 pages.

- `vanWinden_Carvalho_Startup_in_Residence_Intermediation_2019.pdf`
  - source: Amsterdam University of Applied Sciences repository.
  - status: SAVED, verified PDF, 12 pages.

### China AI policy

- `Tian_Li_Liao_Xu_AI_Pilot_Future_Industry_Entry_Geog_2025.pdf`
  - source: 地理学报 official PDF route.
  - status: SAVED, verified PDF.

- `Zhong_Ding_Lin_Wei_AI_Pilot_Customer_Diversification_FEM_2025.pdf`
  - source: 上海财经大学期刊社 official PDF route.
  - status: SAVED, verified PDF, 18 pages.

- `ZhouShitong_WangXiaodan_ShiYutang_AI_Pilot_Industrial_Chain_Resilience_KJJB_2025.pdf`
  - source: 科技进步与对策 official PDF route.
  - status: SAVED, verified PDF.

## Not Saved

- Zhou, `AI Industrial Policy and Entrepreneurial Dynamics`
  - SSRN `5496279`; command-line PDF route returned Cloudflare challenge HTML. MCP found metadata only.

- Bao, Lou & Sun, `Generative AI and Entrepreneurial Entry`
  - SSRN `5167018`; command-line PDF route returned Cloudflare challenge HTML. MCP found metadata only.

- Bena, Bian & Giannetti, `Prompted to Start`
  - SSRN `5749564`; MCP found metadata only.

- Gupta, Qian, Simintzi & Sun, `Generative AI and Entrepreneurship`
  - SSRN `5971474`; command-line PDF route returned Cloudflare challenge HTML. MCP found metadata only.

- Edler & Georghiou, `Public Procurement and Innovation: Resurrecting the Demand Side`
  - ScienceDirect page located; command-line routes returned HTML. Needs browser/institutional manual save.

- Edler & Yeow, `Connecting Demand and Supply`
  - DOI page is OA, Manchester page records CC BY; command-line routes returned ScienceDirect HTML. Needs browser manual save.

- Booth, `Limited Liability and the Efficient Allocation of Resources`
  - Northwestern Law Review PDF is readable in browser; command-line route returned WordPress 404 HTML. Needs browser manual save.

- Krieger, Funer & Prufer, `The Participation of Young Firms in Public Procurement`
  - EconStor PDF readable in browser; command-line route returned Anubis challenge HTML. Needs browser manual save.

- Artunc & Guinnane, `Partnership as Experimentation`
  - OUP PDF readable in browser and Figshare page reports CC BY 4.0; command-line save failed. Needs browser manual save.

## QA

- `find ... -iname '*.pdf' | wc -l`: 46.
- `file` found no non-PDF files with `.pdf` extension after cleanup.
- `pdfinfo` produced minor xref reconstruction warnings for a few PDFs, but they remain recognized as PDFs.
