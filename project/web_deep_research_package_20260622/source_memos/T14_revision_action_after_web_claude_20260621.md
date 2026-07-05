# Revision Action List After Web Claude Feedback

Date: 2026-06-21

## 1. Package Noise Fixed

This revised Claude upload package removes two misleading elements from the first version:

- The old v3 BibTeX index that discussed `PriceDelay` / `PEAD` as earlier Y-reconstruction paths.
- The full-UTD-export agent prompt that expected full Zotero CSV/BibTeX files not present in this lightweight Claude package.

The true project entry is now:

- `core_docs/T14_PROJECT_README.md`
- `core_docs/AGENTS.md`
- `01_CURRENT_STATUS_AND_JUDGMENT.md`
- `02_CLAUDE_DISCUSSION_PROMPT.md`

## 2. Manual Review Gate

The most urgent empirical cleanup is not another outcome regression. It is human validation of:

`annotation/walk_the_talk_construct_review_20260620.csv`

Columns to fill or verify:

- `pre_disclosure_genuine`
- `entry_genuine`
- `is_walk_the_talk`
- `notes`

Priority review strata:

1. `S1_walk_the_talk_hit`
2. `S2_recognition_hit`
3. `acct_hi == 1`, because accounting / recognition language is the strongest distinctiveness claim
4. high-impact firms such as 神州数码 and other cases that could dominate the narrative
5. sentences that may be policy quotation, standards participation, generic industry description, institution-name fragments, or irrelevant data-policy boilerplate

Decision gate:

- If S1/S2 human true-positive rate remains at or above 80%, and `acct` hits are mostly firm-specific data-resource recognition / accounting expressions, keep Part 2 in the main paper as action-backed construct validity.
- If the true-positive rate drops materially below 80%, move Part 2 to appendix or robustness, and write the paper as pure disclosure-structure verifiability.

## 3. Frozen Table Map

Do not add more downstream outcomes before advisor discussion. Freeze the table plan as follows:

| Table | Role | Main Content |
|---|---|---|
| Table 1 | Sample and descriptive statistics | treatment cities, exposure groups, main Y distribution |
| Table 2 | Main DID | `dx_wstr17 -> asset_trade_kw`; `strict_at_kw` as strong companion; `DU_kw` only broad auxiliary |
| Table 3 | Strong FE design | Firm FE + City-Year FE + PreWash x Year FE |
| Table 4 | 2024 accounting-rule handling | drop 2024, PreWash x 2024, Industry x 2024 FE |
| Table 5 | Ratio/share robustness | `asset_trade_share`, `strict_share`, `verif_noinst_share`, plus length / broad-talk concerns |
| Table 6 | Excluding data-washing / dilution | dose-response patterns and composition-artifact interpretation |
| Table 7 | Action-backed construct validity | clean `sig_pre_hi` predicting 2024/2025 data-resource recognition; `acct` distinctiveness; general-capitalization negative control |
| Appendix | Dead arms | market reaction, analyst environment, debt contracting, bond spread, deed/listing panel gates |

## 4. Advisor Question

Do not ask the advisor: "Can we find another outcome?"

Ask this instead:

> Can this paper take "data-market infrastructure makes corporate data-economy disclosure more verifiable, and the induced disclosure is action-backed by later data-resource recognition" as the endpoint? If not, what directly observable hard-action outcome is worth collecting, given that market reaction, analyst, debt contracting, and bond-spread routes have already failed?

## 5. Current Go / No-Go

Current recommendation:

> Go, but as a disclosure-behavior / policy-infrastructure paper. Do not overclaim economic consequences.

Allowed claim:

> Data exchanges provide institutional templates and verification apparatus for data-economy disclosure. Firms with prior broad data narratives shift toward more verifiable and institution-function-linked expressions, and those expressions have action-backed validity in later balance-sheet recognition.

Forbidden claims:

- data exchanges cure data-washing
- data exchanges improve real data capability
- data exchanges have proven capital-market consequences
- data exchanges improve financing, analyst information environment, or bond pricing
- data exchanges improve information efficiency
