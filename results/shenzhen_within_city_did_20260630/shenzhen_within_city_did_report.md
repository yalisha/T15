# Shenzhen Within-City Industry Exposure DID

## Design

- Unit: Shenzhen industry x month.
- Shock: 2024-07 new Company Law implementation.
- Main treatment intensity: pre-reform industry OPC saturation, mean opc_new / all_llc_new over 2021-2023.
- Main model: outcome ~ Post2024-07 x exposure + industry FE + month FE.
- Inference is diagnostic only: one city and 12-13 industry clusters are too few for publication-grade standard errors.

## Data Status

- Source: `/Users/mac/computerscience/23实证选题探索/T15/data_fill/OPC暴露强度DID_空取数模板.csv`.
- Near-complete sample: 13 industries.
- Strict balanced sample: 12 industries.
- Industries with large missing blocks are excluded from this pilot automatically.

## Main Readout

- Continuous exposure, `opc_share`: coefficient = -0.0246, i.e. -2.46 pp per 1 SD higher pre-reform OPC saturation; wild-cluster p = 0.489, permutation p = 0.269.
- High-tier vs all lower tiers, `opc_share`: coefficient = 0.0557, i.e. 5.57 pp; wild-cluster p = 0.271, permutation p = 0.271.
- Event-study pre coefficients: mean = 0.47 pp, mean absolute = 0.78 pp.
- Event-study post coefficients: mean = -2.00 pp, mean absolute = 2.00 pp.

## Files

- `industry_exposure_summary.csv`
- `did_results.csv`
- `event_study_exposure.csv`
- `opc_share_by_exposure_group.csv`
- `opc_share_by_exposure_group.svg`
- `event_study_opc_share.svg`
- `event_study_asinh_opc.svg`

## Bottom Line

This is a useful diagnostic pilot, not a final design. In the current Shenzhen-only file, the continuous exposure result on opc_share is negative and not statistically persuasive; the high-tier binary result is positive but also not statistically persuasive under wild-cluster and permutation checks. The strongest current interpretation is no clean city-internal DID pulse yet. The next useful step is to finish the remaining Shenzhen low-industry cells or expand to other cities so month shocks and industry shocks can be separated more credibly.
