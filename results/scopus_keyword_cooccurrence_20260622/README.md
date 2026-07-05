# Scopus Keyword Co-occurrence Package

Date: 2026-06-22

Input CSV:

`/Users/mac/computerscience/23实证选题探索/T15/bib/export_e98d0c62-d3ba-4d58-8745-d9940c4e4dca_2026-06-21T225808.975439675.csv`

## Which Output To Use

- Use `target_management_finance_subset/` for current topic selection. It keeps 9,119 records from 15 management / finance / IS / innovation sources and removes the medical-internet and miscellaneous book/conference noise.
- Use the root-level report only as an audit of the full Scopus export. The full pool has 12,027 records but is visibly contaminated by `Journal of Medical Internet Research` and health keywords.

## Main Files

- `target_management_finance_subset/report_scopus_keyword_cooccurrence_20260622.md`: concise Chinese report.
- `target_management_finance_subset/tables/source_keyword_focus.csv`: top keywords by source title; best file for asking what each journal is doing.
- `target_management_finance_subset/tables/keyword_counts_author.csv`: clean author-keyword frequency table.
- `target_management_finance_subset/tables/combined_keyword_pairs_top.csv`: high-frequency keyword co-occurrence pairs.
- `target_management_finance_subset/network/community_summary.csv`: detected keyword-network communities.
- `target_management_finance_subset/network/combined_keyword_network.graphml`: graph file for Gephi or Cytoscape.
- `target_management_finance_subset/charts/combined_keyword_network_top.svg`: quick visual network map.
- `scripts/run_scopus_keyword_analysis_20260622.py`: reproducible script.

## Initial Read

The target subset is dominated by four visible lanes:

1. Finance / emerging-market empirical lane: financing constraints, green innovation, ESG, corporate governance, information asymmetry, digital finance, digital economy.
2. AI / IS / decision lane: artificial intelligence, machine learning, LLMs, decision support systems, social media, textual analysis.
3. Innovation / technology-adoption lane: innovation, technological development, technology adoption, patents, manufacturing, SMEs, spillover.
4. Operations / platform lane: supply chain, supply chain resilience, blockchain, e-commerce, dynamic capabilities, sales, consumer behavior.

For current T15 purposes, these are direction maps only. They do not solve the core research-design problem. A candidate topic still needs a hard X, a mature Y, and a first-pass kill gate.
