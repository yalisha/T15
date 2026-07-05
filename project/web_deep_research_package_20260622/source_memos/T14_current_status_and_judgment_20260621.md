# T14 Current Status and Judgment

Date: 2026-06-21

## Blunt Status

T14 is not dead. But it should be written with a lower ceiling and a disciplined claim:

> Data-exchange infrastructure changes the structure of corporate data-economy disclosure toward verifiable, institution-function-linked expressions, especially among firms with prior data-washing exposure.

The realistic paper is a disclosure-behavior paper with action-backed construct validity. It is not currently an economic-consequence paper.

## What Still Stands

### 1. Main DID Design

- X: local city data exchange / data trading platform establishment.
- Core identification: `DID_city x PreWash_i + firm FE + city-year FE`.
- Interpretation: city-year FE absorb treated-city selection and all city-level time-varying shocks. Identification is within-city, comparing firms with different pre-2016/2017 data-washing exposure.
- Main exposure: `dx_wstr17`, strict prior data-washing exposure.
- Auxiliary exposure: `dx_wany17`, broad prior data-washing exposure.

### 2. Main Outcome Is Verifiable Disclosure

The most defensible Y is not broad data-talk. It is institution-function-linked verifiable disclosure:

- `asset_trade_kw`: data asset, data transaction, listing, registration, valuation, accounting recognition, circulation, transaction-related expressions.
- `strict_at_kw`: narrower version, stronger but smaller.
- Ratio/share versions are robustness, not the main story.
- `DU_kw` is broad auxiliary evidence and should not be equal-ranked with `asset_trade_kw`.

### 3. Main Result

The strongest line is:

- `dx_wstr17 -> asset_trade_kw` survives the stricter city-year and exposure-year structure, with coefficient around `0.0496`, p around `0.038`.
- `dx_wstr17 -> strict_at_kw` is stronger, coefficient around `0.0211`, p around `0.005`.
- 2024 accounting-rule handling does not kill the result: drop 2024, `PreWash x 2024`, and `Industry x 2024 FE` checks remain supportive.

### 4. Excluding the Bad Alternative

The "it is just more data-washing / verifiability dilution" alternative is not supported by the decisive dose-response checks:

- If dilution were real, negative density effects should be stronger among high data-narrative firms.
- Instead, negative full-sample patterns disappear or turn positive in high data-narrative layers.
- The better interpretation is composition artifact in low/zero-narrative samples, not true verifiability dilution.

### 5. Newest Add-On: Action-Backed Validity

The 2026-06-20 walk-the-talk build is important. It strips policy boilerplate and false-positive contexts, then checks whether pre-2024 verifiable disclosure predicts 2024/2025 data-resource balance-sheet recognition.

Key facts:

- Clean firm-year rows: `38,264`.
- Clean audit sentence rows: `11,377`.
- Correct core sample: `exp_B=1 & treat_city=1`, N=`674`, entry positives=`32`.
- `sig_pre_hi_clean`: entry lift `+6.62 pp`, Fisher p=`0.001227`, logit p=`0.007956`.
- Calibration is decent for a sparse validation task: top predicted-risk tercile observed rate `10.22%` vs mean predicted `10.38%`.
- LLM first-pass construct validity after cleaning: retained S1+S2 genuine rate `24/25 = 96%`.

Interpretation: this is not a second-stage causal outcome. It is a construct-validity / action-backed validation layer showing that the disclosure signal is not pure wording.

## What Failed or Should Stay Internal

### Market Reaction

Annual-report disclosure-window `absCAR3` and related versions are essentially null. Signs are unstable and not robust.

### Analyst Information Environment

Dispersion, forecast error, and analyst following do not support the expected mechanism. Some signs go the wrong way or vanish under stricter specifications.

### Debt Contracting

Cost of debt, trade credit, and long-term debt share do not produce usable evidence.

### Bond Spread

Bond spread pilot failed at the power gate. Direct A-share linked credit-bond treated-post firm-years are too sparse for `dx_wstr17` use.

### Deed / Listing / Registration Panel

The deed path remains yellow / not ready:

- hard recognition firm-years exist, mostly 2024;
- text deed hits after heuristic cleaning are only `50`, below the desired `150` review gate;
- treated-post deed firm-years are around `21` for strict exposure and `26` for broad exposure.

Do not promote deed/listing/registration to a main Y without human review and expanded data.

## My Recommended Direction

### Best Current Path

Write T14 as:

> A paper on how data-market infrastructure induces verifiable corporate disclosure before market transaction volume or downstream financing effects are visible.

The contribution is about disclosure infrastructure and verifiability, not firm value.

### Paper Logic

1. Data exchanges create institutional templates and verification apparatus for data assets.
2. Firms with prior loose data narratives have the most room and pressure to shift.
3. Their annual reports shift toward assetization, registration, valuation, transaction, and accounting-recognition language.
4. This is not simply more data talk or mechanical 2024 accounting-rule fallout.
5. The induced disclosure has action-backed validity because it predicts later data-resource balance-sheet recognition, especially for recognition/accounting language.

### Ceiling

Do not pitch this as top-tier unless a genuinely strong consequence or external hard action panel is found. Current ceiling is more like a solid B-level disclosure/policy paper, possibly Chinese accounting/management or AJG2-ish if written cleanly.

## What To Ask Claude

Ask Claude to pressure-test three questions:

1. Is "verifiable disclosure + action-backed validation" enough as the endpoint?
2. How should the contribution be framed so it does not sound like a weak economic-consequence paper?
3. If a downstream consequence is mandatory, what is the one most plausible outcome that avoids the already-failed market/analyst/debt/bond routes?

## Immediate Next Steps I Would Actually Do

1. Build the paper table map: main effect, event/pretrend, 2024 accounting-rule checks, ratio/share robustness, dilution exclusion, action-backed validation, dead-arm appendix.
2. Human spot-check the 2026-06-20 construct review, especially the retained recognition/accounting hits and any high-leverage firms.
3. Decide with advisor whether the paper can stop at disclosure/information-infrastructure contribution.
4. If not enough, do not randomly test more outcomes. First identify a theoretically direct hard-action endpoint with observable data and a sample-size gate.

