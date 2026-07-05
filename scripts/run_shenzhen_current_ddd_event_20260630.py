#!/usr/bin/env python3
"""Current Shenzhen DDD event-study plot for Company Law x OPC x AI exposure."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import html
import math

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data_fill" / "OPC暴露强度DID_空取数模板.csv"
OUT = ROOT / "results" / "shenzhen_current_ddd_event_20260630"
EVENT_MONTH = "2024-07"
BASELINE_REL = -1


def normal_pvalue(t: float) -> float:
    if not math.isfinite(t):
        return math.nan
    return math.erfc(abs(t) / math.sqrt(2.0))


def clean_count(s: pd.Series) -> pd.Series:
    return pd.to_numeric(
        s.astype("string").str.replace(",", "", regex=False).str.strip().replace({"": pd.NA}),
        errors="coerce",
    )


def rel_month(month: str, base: str = EVENT_MONTH) -> int:
    y, m = map(int, month.split("-"))
    by, bm = map(int, base.split("-"))
    return (y - by) * 12 + (m - bm)


def add_months(month: str, offset: int) -> str:
    y, m = map(int, month.split("-"))
    idx = y * 12 + (m - 1) + offset
    return f"{idx // 12}-{idx % 12 + 1:02d}"


def read_panel() -> pd.DataFrame:
    df = pd.read_csv(INPUT, encoding="utf-8-sig")
    for col in ["opc_new", "all_llc_new", "placebo_new"]:
        df[col] = clean_count(df[col])
    df = df[df["city"] == "深圳"].copy()
    df["valid"] = df["opc_new"].notna() & df["all_llc_new"].notna() & (df["all_llc_new"] >= df["opc_new"])
    df["rel_month"] = df["year_month"].map(rel_month)
    df["is_high"] = (df["opc_tier"] == "high").astype(int)
    return df


def industry_summary(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for industry, g in df.groupby("industry", sort=True):
        rows.append(
            {
                "industry": industry,
                "opc_tier": g["opc_tier"].iloc[0],
                "valid_months": int(g["valid"].sum()),
                "pre_valid_months": int(((g["year_month"] < EVENT_MONTH) & g["valid"]).sum()),
                "post_valid_months": int(((g["year_month"] >= EVENT_MONTH) & g["valid"]).sum()),
            }
        )
    out = pd.DataFrame(rows)
    out["near_complete"] = (out["valid_months"] >= 60) & (out["pre_valid_months"] >= 30) & (out["post_valid_months"] >= 20)
    out["strict_balanced"] = out["valid_months"].eq(65)
    return out


def build_long(df: pd.DataFrame, industries: list[str]) -> pd.DataFrame:
    d = df[df["industry"].isin(industries) & df["valid"]].copy()
    d["non_opc_new"] = d["all_llc_new"] - d["opc_new"]
    rows = []
    for form, col, opc_form in [("OPC", "opc_new", 1), ("Non-OPC LLC", "non_opc_new", 0)]:
        sub = d[["industry", "opc_tier", "year_month", "rel_month", "is_high", col]].rename(columns={col: "new_count"}).copy()
        sub["form"] = form
        sub["opc_form"] = opc_form
        rows.append(sub)
    long = pd.concat(rows, ignore_index=True)
    long["asinh_new_count"] = np.arcsinh(long["new_count"].astype(float))
    long["industry_form_fe"] = long["industry"] + "|" + long["form"]
    long["month_form_fe"] = long["year_month"] + "|" + long["form"]
    long["industry_month_fe"] = long["industry"] + "|" + long["year_month"]
    return long


@dataclass
class Fit:
    names: list[str]
    beta: np.ndarray
    se: np.ndarray
    t: np.ndarray
    p: np.ndarray
    n_obs: int
    n_clusters: int
    rank: int
    r2: float


def build_design(df: pd.DataFrame, covariates: list[str], fe_vars: list[str]) -> tuple[np.ndarray, list[str]]:
    parts = [np.ones((len(df), 1), dtype=float)]
    names = ["Intercept"]
    for cov in covariates:
        parts.append(df[[cov]].to_numpy(dtype=float))
        names.append(cov)
    for fe in fe_vars:
        vals = df[fe].astype(str)
        cats = sorted(vals.unique())
        arr = vals.to_numpy()
        for cat in cats[1:]:
            parts.append((arr == cat).astype(float).reshape(-1, 1))
            names.append(f"{fe}={cat}")
    return np.hstack(parts), names


def fit_ols(df: pd.DataFrame, outcome: str, covariates: list[str], fe_vars: list[str], cluster_var: str) -> Fit:
    d = df.dropna(subset=[outcome, cluster_var] + covariates + fe_vars).copy()
    y = d[outcome].to_numpy(dtype=float)
    x, names = build_design(d, covariates, fe_vars)
    beta, *_ = np.linalg.lstsq(x, y, rcond=None)
    resid = y - x @ beta
    xtx_inv = np.linalg.pinv(x.T @ x)
    clusters = d[cluster_var].astype(str).to_numpy()
    unique_clusters = sorted(set(clusters))
    meat = np.zeros((x.shape[1], x.shape[1]))
    for c in unique_clusters:
        mask = clusters == c
        xu = x[mask].T @ resid[mask]
        meat += np.outer(xu, xu)
    n = len(y)
    rank = int(np.linalg.matrix_rank(x))
    g = len(unique_clusters)
    scale = (g / (g - 1)) * ((n - 1) / max(n - rank, 1)) if g > 1 else 1.0
    vcov = scale * xtx_inv @ meat @ xtx_inv
    se = np.sqrt(np.maximum(np.diag(vcov), 0))
    t = np.divide(beta, se, out=np.full_like(beta, np.nan), where=se > 0)
    p = np.array([normal_pvalue(v) for v in t])
    sst = float(((y - y.mean()) ** 2).sum())
    r2 = 1 - float((resid**2).sum()) / sst if sst > 0 else math.nan
    return Fit(names, beta, se, t, p, n, g, rank, r2)


def event_study(long: pd.DataFrame, spec: str) -> pd.DataFrame:
    d = long.copy()
    rels = sorted(int(r) for r in d["rel_month"].unique() if int(r) != BASELINE_REL)
    covariates = []
    rel_to_name = {}
    for r in rels:
        name = f"rel_{'m' + str(abs(r)) if r < 0 else 'p' + str(r)}_opc_high"
        d[name] = (d["rel_month"].eq(r).astype(int) * d["opc_form"] * d["is_high"]).astype(float)
        covariates.append(name)
        rel_to_name[r] = name
    fit = fit_ols(
        d,
        "asinh_new_count",
        covariates,
        ["industry_form_fe", "month_form_fe", "industry_month_fe"],
        "industry",
    )
    rows = []
    for r, name in rel_to_name.items():
        idx = fit.names.index(name)
        coef = float(fit.beta[idx])
        se = float(fit.se[idx])
        rows.append(
            {
                "spec": spec,
                "rel_month": r,
                "calendar_month": add_months(EVENT_MONTH, r),
                "baseline_month": add_months(EVENT_MONTH, BASELINE_REL),
                "term": name,
                "coef_asinh": coef,
                "se_cluster_industry": se,
                "ci_low": coef - 1.96 * se,
                "ci_high": coef + 1.96 * se,
                "coef_x100": coef * 100,
                "ci_low_x100": (coef - 1.96 * se) * 100,
                "ci_high_x100": (coef + 1.96 * se) * 100,
                "t_cluster": float(fit.t[idx]),
                "p_norm_cluster": float(fit.p[idx]),
                "n_obs": fit.n_obs,
                "n_clusters": fit.n_clusters,
                "rank": fit.rank,
                "r2": fit.r2,
            }
        )
    return pd.DataFrame(rows)


def overall_ddd(long: pd.DataFrame, spec: str) -> dict[str, object]:
    d = long.copy()
    d["post_opc_high"] = (d["year_month"].ge(EVENT_MONTH).astype(int) * d["opc_form"] * d["is_high"]).astype(float)
    fit = fit_ols(
        d,
        "asinh_new_count",
        ["post_opc_high"],
        ["industry_form_fe", "month_form_fe", "industry_month_fe"],
        "industry",
    )
    idx = fit.names.index("post_opc_high")
    coef = float(fit.beta[idx])
    se = float(fit.se[idx])
    return {
        "spec": spec,
        "term": "post_opc_high",
        "coef_asinh": coef,
        "se_cluster_industry": se,
        "coef_x100": coef * 100,
        "ci_low_x100": (coef - 1.96 * se) * 100,
        "ci_high_x100": (coef + 1.96 * se) * 100,
        "t_cluster": float(fit.t[idx]),
        "p_norm_cluster": float(fit.p[idx]),
        "n_obs": fit.n_obs,
        "n_clusters": fit.n_clusters,
        "rank": fit.rank,
        "r2": fit.r2,
    }


def write_svg(event: pd.DataFrame, out: Path, title: str) -> None:
    width, height = 1040, 560
    left, right, top, bottom = 74, 32, 56, 72
    plot_w = width - left - right
    plot_h = height - top - bottom
    d = event.sort_values("rel_month").copy()
    x_min, x_max = int(d["rel_month"].min()), int(d["rel_month"].max())
    y_min = float(min(d["ci_low_x100"].min(), 0))
    y_max = float(max(d["ci_high_x100"].max(), 0))
    pad = (y_max - y_min) * 0.08 if y_max > y_min else 10
    y_min -= pad
    y_max += pad

    def sx(x: float) -> float:
        return left + (x - x_min) / (x_max - x_min) * plot_w

    def sy(y: float) -> float:
        return top + (y_max - y) / (y_max - y_min) * plot_h

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{left}" y="30" font-family="Arial, sans-serif" font-size="20" font-weight="700">{html.escape(title)}</text>',
        f'<line x1="{left}" y1="{sy(0):.2f}" x2="{left + plot_w}" y2="{sy(0):.2f}" stroke="#6b7280" stroke-width="1.2"/>',
        f'<line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke="#111827"/>',
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#111827"/>',
    ]
    for frac in np.linspace(0, 1, 7):
        yv = y_min + (y_max - y_min) * frac
        y = sy(yv)
        parts.append(f'<line x1="{left}" y1="{y:.2f}" x2="{left + plot_w}" y2="{y:.2f}" stroke="#e5e7eb"/>')
        parts.append(f'<text x="{left - 8}" y="{y + 4:.2f}" text-anchor="end" font-family="Arial" font-size="11" fill="#374151">{yv:.0f}</text>')
    for x in range(x_min, x_max + 1, 6):
        parts.append(f'<line x1="{sx(x):.2f}" y1="{top + plot_h}" x2="{sx(x):.2f}" y2="{top + plot_h + 5}" stroke="#111827"/>')
        parts.append(f'<text x="{sx(x):.2f}" y="{top + plot_h + 22}" text-anchor="middle" font-family="Arial" font-size="11" fill="#374151">{x}</text>')
    for x, label in [(BASELINE_REL, "base 2024-06"), (0, "2024-07")]:
        color = "#4b5563" if x == BASELINE_REL else "#991b1b"
        dash = "4 4" if x == BASELINE_REL else "5 4"
        parts.append(f'<line x1="{sx(x):.2f}" y1="{top}" x2="{sx(x):.2f}" y2="{top + plot_h}" stroke="{color}" stroke-dasharray="{dash}" stroke-width="1.4"/>')
        parts.append(f'<text x="{sx(x) + 5:.2f}" y="{top + (16 if x == 0 else 34)}" font-family="Arial" font-size="12" fill="{color}">{label}</text>')
    points = []
    for _, row in d.iterrows():
        x = sx(float(row["rel_month"]))
        y = sy(float(row["coef_x100"]))
        yl = sy(float(row["ci_low_x100"]))
        yh = sy(float(row["ci_high_x100"]))
        parts.append(f'<line x1="{x:.2f}" y1="{yl:.2f}" x2="{x:.2f}" y2="{yh:.2f}" stroke="#93c5fd" stroke-width="1.2"/>')
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.6" fill="#2563eb"/>')
        points.append(f"{x:.2f},{y:.2f}")
    parts.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="#2563eb" stroke-width="2"/>')
    parts.append(f'<text x="{width / 2:.2f}" y="{height - 25}" text-anchor="middle" font-family="Arial" font-size="13" fill="#111827">Months relative to 2024-07 Company Law implementation</text>')
    parts.append(f'<text x="18" y="{top + plot_h / 2:.2f}" transform="rotate(-90 18 {top + plot_h / 2:.2f})" text-anchor="middle" font-family="Arial" font-size="13" fill="#111827">DDD coefficient, asinh points x 100</text>')
    parts.append("</svg>")
    out.write_text("\n".join(parts), encoding="utf-8")


def write_report(summary: pd.DataFrame, overall: pd.DataFrame, event_all: pd.DataFrame, event_low: pd.DataFrame) -> None:
    main = overall[overall["spec"] == "high_vs_all"].iloc[0]
    low = overall[overall["spec"] == "high_vs_low_only"].iloc[0]
    post_all = event_all[event_all["rel_month"] >= 0]
    pre_all = event_all[event_all["rel_month"] < 0]
    lines = [
        "# Shenzhen Current DDD Event Study",
        "",
        "## Design",
        "",
        "- Unit: Shenzhen industry x month x organization form.",
        "- Forms: OPC vs non-OPC LLC, where non-OPC = all_llc_new - opc_new.",
        "- Treatment contrast: high-tier AI-exposed industries vs comparison industries.",
        "- Event month: 2024-07; baseline month: 2024-06.",
        "- Model: asinh(new_count) on event-month x OPC x high-tier terms, with industry x form FE, month x form FE, and industry x month FE.",
        "",
        "## Main Coefficients",
        "",
        f"- High vs all comparison: post DDD = {main['coef_x100']:.1f} asinh-points x100, SE = {main['se_cluster_industry'] * 100:.1f}, p(norm, clustered by industry) = {main['p_norm_cluster']:.3f}.",
        f"- High vs low-only comparison: post DDD = {low['coef_x100']:.1f} asinh-points x100, SE = {low['se_cluster_industry'] * 100:.1f}, p(norm, clustered by industry) = {low['p_norm_cluster']:.3f}.",
        f"- High-vs-all pre-event coefficients: mean = {pre_all['coef_x100'].mean():.1f}, mean absolute = {pre_all['coef_x100'].abs().mean():.1f}.",
        f"- High-vs-all post-event coefficients: mean = {post_all['coef_x100'].mean():.1f}, mean absolute = {post_all['coef_x100'].abs().mean():.1f}.",
        "",
        "## Interpretation",
        "",
        "The sign to hope for is positive after 2024-07: high-AI-exposure industries should shift more toward OPC relative to non-OPC LLC than lower-exposure industries. This current Shenzhen-only plot is still diagnostic, not final evidence, because it has one city and only 13 near-complete industries.",
        "",
        "## Files",
        "",
        "- `ddd_event_high_vs_all.csv`",
        "- `ddd_event_high_vs_all.svg`",
        "- `ddd_event_high_vs_low_only.csv`",
        "- `ddd_event_high_vs_low_only.svg`",
        "- `ddd_overall_results.csv`",
        "- `ddd_event_report.md`",
        "",
    ]
    (OUT / "ddd_event_report.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    df = read_panel()
    summary = industry_summary(df)
    summary.to_csv(OUT / "industry_sample_summary.csv", index=False, encoding="utf-8-sig")

    near = summary.loc[summary["near_complete"], "industry"].tolist()
    near_low = summary.loc[summary["near_complete"] & summary["opc_tier"].isin(["high", "low"]), "industry"].tolist()
    long_all = build_long(df, near)
    long_low = build_long(df, near_low)

    event_all = event_study(long_all, "high_vs_all")
    event_low = event_study(long_low, "high_vs_low_only")
    event_all.to_csv(OUT / "ddd_event_high_vs_all.csv", index=False, encoding="utf-8-sig")
    event_low.to_csv(OUT / "ddd_event_high_vs_low_only.csv", index=False, encoding="utf-8-sig")

    overall = pd.DataFrame([overall_ddd(long_all, "high_vs_all"), overall_ddd(long_low, "high_vs_low_only")])
    overall.to_csv(OUT / "ddd_overall_results.csv", index=False, encoding="utf-8-sig")

    write_svg(event_all, OUT / "ddd_event_high_vs_all.svg", "DDD Event Study: OPC x High-AI Industries, Shenzhen")
    write_svg(event_low, OUT / "ddd_event_high_vs_low_only.svg", "DDD Event Study: OPC x High-AI vs Low Industries, Shenzhen")
    write_report(summary, overall, event_all, event_low)

    print(f"wrote {OUT}")
    print(overall.to_string(index=False))
    print("\\nAround event, high_vs_all")
    print(event_all[(event_all["rel_month"] >= -6) & (event_all["rel_month"] <= 8)][["rel_month", "calendar_month", "coef_x100", "ci_low_x100", "ci_high_x100", "p_norm_cluster"]].to_string(index=False))


if __name__ == "__main__":
    main()
