#!/usr/bin/env python3
"""Run the first Shenzhen pilot diagnostics for the T15 v2 Tianyancha panel."""

from __future__ import annotations

from pathlib import Path
import math

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data_fill" / "T15_v2_分组口径_软件业新设_取数表_2024-01至2026-05.csv"
OUT = ROOT / "results" / "t15_v2_shenzhen_pilot_20260627"

COUNT_COLS = ["sw_all_new", "sw_opc_new", "placebo_nonai_opc_new"]
EVENT_DATE = pd.Timestamp("2024-07-01")
LONGGANG = "龙岗区"
CLEAN_CONTROLS = ["福田区", "宝安区", "罗湖区"]
ALL_FILLED_SHENZHEN = ["南山区", "龙岗区", "龙华区", "福田区", "宝安区", "罗湖区"]
DISTRICT_EN = {
    "南山区": "Nanshan",
    "龙岗区": "Longgang",
    "龙华区": "Longhua",
    "福田区": "Futian",
    "宝安区": "Baoan",
    "罗湖区": "Luohu",
}


def parse_month(value: object) -> pd.Timestamp:
    text = str(value).strip()
    for fmt in ("%y-%b", "%b-%y", "%Y-%m", "%Y/%m"):
        try:
            return pd.to_datetime(text, format=fmt)
        except ValueError:
            pass
    parsed = pd.to_datetime(text, errors="coerce")
    if pd.isna(parsed):
        raise ValueError(f"Cannot parse year_month value: {value!r}")
    return parsed


def read_panel() -> pd.DataFrame:
    df = pd.read_csv(INPUT, encoding="utf-8-sig")
    for col in COUNT_COLS:
        df[col] = (
            df[col]
            .astype("string")
            .str.strip()
            .str.replace(",", "", regex=False)
            .replace({"": pd.NA})
        )
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["date"] = df["year_month"].map(parse_month)
    df["month_id"] = df["date"].dt.strftime("%Y-%m")
    df["district_en"] = df["district"].map(DISTRICT_EN).fillna(df["district"])
    df["complete_counts"] = df[COUNT_COLS].notna().all(axis=1)

    for col in COUNT_COLS:
        df[f"asinh_{col}"] = np.arcsinh(df[col])
    df["opc_share"] = df["sw_opc_new"] / df["sw_all_new"]
    df.loc[df["sw_all_new"] <= 0, "opc_share"] = np.nan
    df["post_longgang_event"] = (df["date"] >= EVENT_DATE).astype(int)
    df["longgang"] = (df["district"] == LONGGANG).astype(int)
    df["treated_post"] = df["longgang"] * df["post_longgang_event"]
    return df


def simple_did(d: pd.DataFrame, outcome: str) -> dict[str, float]:
    grouped = d.groupby(["longgang", "post_longgang_event"], dropna=False)[outcome].mean()
    t_pre = grouped.get((1, 0), math.nan)
    t_post = grouped.get((1, 1), math.nan)
    c_pre = grouped.get((0, 0), math.nan)
    c_post = grouped.get((0, 1), math.nan)
    return {
        "treated_pre_mean": t_pre,
        "treated_post_mean": t_post,
        "control_pre_mean": c_pre,
        "control_post_mean": c_post,
        "simple_did": (t_post - t_pre) - (c_post - c_pre),
    }


def fit_did(d: pd.DataFrame, outcome: str) -> dict[str, object]:
    model_data = d.dropna(subset=[outcome, "treated_post", "district", "month_id"]).copy()
    formula = f"{outcome} ~ treated_post + C(district) + C(month_id)"
    result = smf.ols(formula, data=model_data).fit(cov_type="HC1")
    out = simple_did(model_data, outcome)
    coef = result.params.get("treated_post", math.nan)
    out.update(
        {
            "outcome": outcome,
            "n_obs": int(result.nobs),
            "coef_fe": coef,
            "se_hc1": result.bse.get("treated_post", math.nan),
            "p_hc1": result.pvalues.get("treated_post", math.nan),
            "r2": result.rsquared,
            "share_coef_pp": coef * 100 if outcome == "opc_share" else math.nan,
            "asinh_approx_pct": (math.exp(coef) - 1) * 100 if outcome.startswith("asinh_") else math.nan,
        }
    )
    return out


def run_specs(df: pd.DataFrame) -> pd.DataFrame:
    specs = [
        {
            "spec": "lg_2024_clean_controls",
            "description": "Longgang vs Futian/Baoan/Luohu, 2024 only",
            "districts": [LONGGANG] + CLEAN_CONTROLS,
            "start": "2024-01-01",
            "end": "2024-12-31",
        },
        {
            "spec": "lg_2024_clean_no_luohu",
            "description": "Longgang vs Futian/Baoan, 2024 only",
            "districts": [LONGGANG, "福田区", "宝安区"],
            "start": "2024-01-01",
            "end": "2024-12-31",
        },
        {
            "spec": "lg_2024_vs_futian",
            "description": "Longgang vs Futian, 2024 only",
            "districts": [LONGGANG, "福田区"],
            "start": "2024-01-01",
            "end": "2024-12-31",
        },
        {
            "spec": "lg_2024_vs_baoan",
            "description": "Longgang vs Baoan, 2024 only",
            "districts": [LONGGANG, "宝安区"],
            "start": "2024-01-01",
            "end": "2024-12-31",
        },
        {
            "spec": "lg_2024_vs_luohu",
            "description": "Longgang vs Luohu, 2024 only",
            "districts": [LONGGANG, "罗湖区"],
            "start": "2024-01-01",
            "end": "2024-12-31",
        },
        {
            "spec": "lg_2024_all_filled_others",
            "description": "Longgang vs all five other filled Shenzhen districts, 2024 only",
            "districts": ALL_FILLED_SHENZHEN,
            "start": "2024-01-01",
            "end": "2024-12-31",
        },
        {
            "spec": "lg_full_clean_controls",
            "description": "Longgang vs Futian/Baoan/Luohu, 2024-01 to 2026-05",
            "districts": [LONGGANG] + CLEAN_CONTROLS,
            "start": "2024-01-01",
            "end": "2026-05-31",
        },
    ]
    outcomes = [
        "opc_share",
        "asinh_sw_opc_new",
        "asinh_sw_all_new",
        "asinh_placebo_nonai_opc_new",
    ]

    rows: list[dict[str, object]] = []
    complete = df[df["complete_counts"]].copy()
    for spec in specs:
        d = complete[
            complete["district"].isin(spec["districts"])
            & (complete["date"] >= pd.Timestamp(spec["start"]))
            & (complete["date"] <= pd.Timestamp(spec["end"]))
        ].copy()
        for outcome in outcomes:
            row = fit_did(d, outcome)
            row.update(
                {
                    "spec": spec["spec"],
                    "description": spec["description"],
                    "districts": "|".join(spec["districts"]),
                    "start": spec["start"],
                    "end": spec["end"],
                }
            )
            rows.append(row)
    return pd.DataFrame(rows)


def event_study_2024(df: pd.DataFrame) -> pd.DataFrame:
    d = df[
        df["complete_counts"]
        & df["district"].isin([LONGGANG] + CLEAN_CONTROLS)
        & (df["date"] >= pd.Timestamp("2024-01-01"))
        & (df["date"] <= pd.Timestamp("2024-12-31"))
    ].copy()
    d["rel_month"] = (d["date"].dt.year - 2024) * 12 + d["date"].dt.month - 7
    rels = sorted(r for r in d["rel_month"].unique() if r != -1)
    name_for_rel = {r: f"event_rel_{'m' + str(abs(r)) if r < 0 else 'p' + str(r)}" for r in rels}
    for r, name in name_for_rel.items():
        d[name] = ((d["longgang"] == 1) & (d["rel_month"] == r)).astype(int)

    rows: list[dict[str, object]] = []
    for outcome in ["opc_share", "asinh_sw_opc_new", "asinh_placebo_nonai_opc_new"]:
        formula = f"{outcome} ~ " + " + ".join(name_for_rel.values()) + " + C(district) + C(month_id)"
        result = smf.ols(formula, data=d.dropna(subset=[outcome])).fit(cov_type="HC1")
        for r, name in name_for_rel.items():
            coef = result.params.get(name, math.nan)
            rows.append(
                {
                    "outcome": outcome,
                    "rel_month": int(r),
                    "calendar_month": (EVENT_DATE + pd.DateOffset(months=int(r))).strftime("%Y-%m"),
                    "coef_vs_2024_06_gap": coef,
                    "se_hc1": result.bse.get(name, math.nan),
                    "p_hc1": result.pvalues.get(name, math.nan),
                    "share_coef_pp": coef * 100 if outcome == "opc_share" else math.nan,
                    "asinh_approx_pct": (math.exp(coef) - 1) * 100 if outcome.startswith("asinh_") else math.nan,
                }
            )
    return pd.DataFrame(rows)


def write_quality_outputs(df: pd.DataFrame) -> None:
    unit_summary = (
        df.groupby(["city", "district", "role", "note"], dropna=False)
        .agg(
            rows=("year_month", "size"),
            complete_counts=("complete_counts", "sum"),
            sw_all_nonblank=("sw_all_new", lambda s: int(s.notna().sum())),
            sw_opc_nonblank=("sw_opc_new", lambda s: int(s.notna().sum())),
            placebo_nonblank=("placebo_nonai_opc_new", lambda s: int(s.notna().sum())),
            sw_all_min=("sw_all_new", "min"),
            sw_all_mean=("sw_all_new", "mean"),
            sw_opc_min=("sw_opc_new", "min"),
            sw_opc_mean=("sw_opc_new", "mean"),
            placebo_min=("placebo_nonai_opc_new", "min"),
            placebo_mean=("placebo_nonai_opc_new", "mean"),
        )
        .reset_index()
    )
    unit_summary.to_csv(OUT / "filled_unit_summary.csv", index=False, encoding="utf-8-sig")

    flags = df[
        df["complete_counts"]
        & (
            (df["sw_opc_new"] > df["sw_all_new"])
            | (df["sw_all_new"] <= 0)
            | (df["placebo_nonai_opc_new"] <= 5)
        )
    ][
        [
            "city",
            "district",
            "role",
            "year_month",
            "month_id",
            "sw_all_new",
            "sw_opc_new",
            "opc_share",
            "placebo_nonai_opc_new",
        ]
    ].copy()
    flags["flag_opc_gt_all"] = flags["sw_opc_new"] > flags["sw_all_new"]
    flags["flag_nonpositive_all"] = flags["sw_all_new"] <= 0
    flags["flag_sparse_placebo_le5"] = flags["placebo_nonai_opc_new"] <= 5
    flags.to_csv(OUT / "data_quality_flags.csv", index=False, encoding="utf-8-sig")


def make_plots(df: pd.DataFrame) -> None:
    d = df[
        df["complete_counts"]
        & df["district"].isin([LONGGANG] + CLEAN_CONTROLS)
        & (df["date"] >= pd.Timestamp("2024-01-01"))
        & (df["date"] <= pd.Timestamp("2024-12-31"))
    ].copy()

    for y, filename, ylabel in [
        ("opc_share", "trend_opc_share_2024_clean_controls.png", "Software OPC share"),
        ("sw_opc_new", "trend_sw_opc_count_2024_clean_controls.png", "Software OPC new firms"),
        (
            "placebo_nonai_opc_new",
            "trend_wholesale_placebo_opc_2024_clean_controls.png",
            "Wholesale OPC new firms",
        ),
    ]:
        fig, ax = plt.subplots(figsize=(10, 5.5))
        for district, sub in d.sort_values("date").groupby("district"):
            ax.plot(sub["date"], sub[y], marker="o", linewidth=1.8, label=DISTRICT_EN.get(district, district))
        ax.axvline(EVENT_DATE, color="black", linestyle="--", linewidth=1.2, label="Longgang event")
        ax.set_title(filename.replace("_", " ").replace(".png", ""))
        ax.set_xlabel("Month")
        ax.set_ylabel(ylabel)
        ax.legend(ncol=2, frameon=False)
        ax.grid(True, alpha=0.25)
        fig.autofmt_xdate()
        fig.tight_layout()
        fig.savefig(OUT / filename, dpi=180)
        plt.close(fig)


def write_report(df: pd.DataFrame, did: pd.DataFrame, events: pd.DataFrame) -> None:
    main = did[did["spec"] == "lg_2024_clean_controls"].copy()
    full = did[did["spec"] == "lg_full_clean_controls"].copy()
    filled_units = df[df["complete_counts"]].groupby(["city", "district"]).size()
    flags = pd.read_csv(OUT / "data_quality_flags.csv", encoding="utf-8-sig")

    def fmt(x: object, digits: int = 3) -> str:
        if pd.isna(x):
            return ""
        return f"{float(x):.{digits}f}"

    lines: list[str] = []
    lines.append("# T15 v2 Shenzhen pilot run")
    lines.append("")
    lines.append(f"- Input: `{INPUT}`")
    lines.append(f"- Output directory: `{OUT}`")
    lines.append(f"- Filled complete rows: {int(df['complete_counts'].sum())}")
    lines.append(f"- Filled complete units: {len(filled_units)}")
    lines.append("- Main clean pilot: Longgang vs Futian/Baoan/Luohu, 2024-01 to 2024-12.")
    lines.append("- Event month: 2024-07, based on Longgang's first strict clean city+AI scene list.")
    lines.append("")
    lines.append("## Data coverage")
    lines.append("")
    lines.append("| city | district | complete months |")
    lines.append("|---|---:|---:|")
    for (city, district), n in filled_units.sort_index().items():
        lines.append(f"| {city} | {district} | {int(n)} |")
    lines.append("")
    lines.append("## Data quality flags")
    lines.append("")
    if flags.empty:
        lines.append("- No complete-row flags under the current checks.")
    else:
        lines.append(f"- Flagged rows: {len(flags)}.")
        for _, row in flags.iterrows():
            lines.append(
                f"- {row['city']} / {row['district']} / {row['year_month']}: "
                f"sw_all={int(row['sw_all_new'])}, sw_opc={int(row['sw_opc_new'])}, "
                f"placebo={int(row['placebo_nonai_opc_new'])}."
            )
    lines.append("")
    lines.append("## Main 2024 DID diagnostics")
    lines.append("")
    lines.append("| outcome | simple DID | FE coef | HC1 se | p | scale note |")
    lines.append("|---|---:|---:|---:|---:|---|")
    for _, row in main.iterrows():
        if row["outcome"] == "opc_share":
            note = f"share coef = {fmt(row['share_coef_pp'], 1)} pp"
        elif str(row["outcome"]).startswith("asinh_"):
            note = f"approx pct = {fmt(row['asinh_approx_pct'], 1)}%"
        else:
            note = ""
        lines.append(
            f"| {row['outcome']} | {fmt(row['simple_did'])} | {fmt(row['coef_fe'])} | "
            f"{fmt(row['se_hc1'])} | {fmt(row['p_hc1'])} | {note} |"
        )
    lines.append("")
    lines.append("## 2024 control-set sensitivity")
    lines.append("")
    lines.append("| spec | outcome | FE coef | HC1 se | p | scale note |")
    lines.append("|---|---|---:|---:|---:|---|")
    sens_specs = [
        "lg_2024_clean_controls",
        "lg_2024_clean_no_luohu",
        "lg_2024_vs_futian",
        "lg_2024_vs_baoan",
        "lg_2024_vs_luohu",
        "lg_2024_all_filled_others",
    ]
    sens_outcomes = ["opc_share", "asinh_sw_opc_new", "asinh_placebo_nonai_opc_new"]
    sensitivity = did[did["spec"].isin(sens_specs) & did["outcome"].isin(sens_outcomes)].copy()
    for _, row in sensitivity.iterrows():
        if row["outcome"] == "opc_share":
            note = f"share coef = {fmt(row['share_coef_pp'], 1)} pp"
        elif str(row["outcome"]).startswith("asinh_"):
            note = f"approx pct = {fmt(row['asinh_approx_pct'], 1)}%"
        else:
            note = ""
        lines.append(
            f"| {row['spec']} | {row['outcome']} | {fmt(row['coef_fe'])} | "
            f"{fmt(row['se_hc1'])} | {fmt(row['p_hc1'])} | {note} |"
        )
    lines.append("")
    lines.append("## Full-window sensitivity")
    lines.append("")
    lines.append("This keeps the same clean controls but extends the window to 2026-05. It is diagnostic only because 2025+ contains national AI shocks and later local policies.")
    lines.append("")
    lines.append("| outcome | FE coef | HC1 se | p | scale note |")
    lines.append("|---|---:|---:|---:|---|")
    for _, row in full.iterrows():
        if row["outcome"] == "opc_share":
            note = f"share coef = {fmt(row['share_coef_pp'], 1)} pp"
        elif str(row["outcome"]).startswith("asinh_"):
            note = f"approx pct = {fmt(row['asinh_approx_pct'], 1)}%"
        else:
            note = ""
        lines.append(f"| {row['outcome']} | {fmt(row['coef_fe'])} | {fmt(row['se_hc1'])} | {fmt(row['p_hc1'])} | {note} |")
    lines.append("")
    lines.append("## Files")
    lines.append("")
    lines.append("- `did_results.csv`: DID and sensitivity estimates.")
    lines.append("- `event_study_2024_clean_controls.csv`: relative-month gap coefficients, omitting 2024-06.")
    lines.append("- `filled_unit_summary.csv`: coverage and count summaries by unit.")
    lines.append("- `data_quality_flags.csv`: mechanical flags such as opc > all.")
    lines.append("- `trend_opc_share_2024_clean_controls.png`, `trend_sw_opc_count_2024_clean_controls.png`, `trend_wholesale_placebo_opc_2024_clean_controls.png`: quick trend plots.")
    lines.append("")
    (OUT / "pilot_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    df = read_panel()
    write_quality_outputs(df)
    did = run_specs(df)
    did.to_csv(OUT / "did_results.csv", index=False, encoding="utf-8-sig")
    events = event_study_2024(df)
    events.to_csv(OUT / "event_study_2024_clean_controls.csv", index=False, encoding="utf-8-sig")
    make_plots(df)
    write_report(df, did, events)
    print(f"Wrote pilot outputs to {OUT}")


if __name__ == "__main__":
    main()
