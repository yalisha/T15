# Shenzhen Current DDD Event Study

## Design

- Unit: Shenzhen industry x month x organization form.
- Forms: OPC vs non-OPC LLC, where non-OPC = all_llc_new - opc_new.
- Treatment contrast: high-tier AI-exposed industries vs comparison industries.
- Event month: 2024-07; baseline month: 2024-06.
- Model: asinh(new_count) on event-month x OPC x high-tier terms, with industry x form FE, month x form FE, and industry x month FE.

## Main Coefficients

- High vs all comparison: post DDD = 25.0 asinh-points x100, SE = 30.9, p(norm, clustered by industry) = 0.418.
- High vs low-only comparison: post DDD = 10.2 asinh-points x100, SE = 30.5, p(norm, clustered by industry) = 0.738.
- High-vs-all pre-event coefficients: mean = 13.3, mean absolute = 15.0.
- High-vs-all post-event coefficients: mean = 38.0, mean absolute = 38.0.

## Interpretation

The sign to hope for is positive after 2024-07: high-AI-exposure industries should shift more toward OPC relative to non-OPC LLC than lower-exposure industries. This current Shenzhen-only plot is still diagnostic, not final evidence, because it has one city and only 13 near-complete industries.

For group-meeting discussion: the high-vs-all event path is mostly positive after 2024-07, which is the direction the DDD story wants. But the pre-period is not perfectly pinned at zero, and the confidence intervals are very wide. The stricter high-vs-low-only version is weaker. The honest read is therefore: there is a visible positive DDD shadow, but not yet a clean result.

## Files

- `ddd_event_high_vs_all.csv`
- `ddd_event_high_vs_all.svg`
- `ddd_event_high_vs_low_only.csv`
- `ddd_event_high_vs_low_only.svg`
- `ddd_overall_results.csv`
- `ddd_event_report.md`
