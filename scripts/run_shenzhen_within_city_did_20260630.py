#!/usr/bin/env python3
"""Run Shenzhen within-city industry exposure DID for the T15 OPC panel."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import calendar
import csv
import html
import math
from typing import Iterable

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data_fill" / "OPC暴露强度DID_空取数模板.csv"
OUT = ROOT / "results" / "shenzhen_within_city_did_20260630"

EVENT_MONTH = "2024-07"
PRE_START = "2021-01"
PRE_END = "2023-12"
BASELINE_REL_MONTH = -1
BOOT_ITERS = 999
PERM_ITERS = 999
RANDOM_SEED = 20260630


def month_range(start: str = "2021-01", end: str = "2026-05") -> list[str]:
    sy, sm = map(int, start.split("-"))
    ey, em = map(int, end.split("-"))
    out: list[str] = []
    y, m = sy, sm
    while (y, m) <= (ey, em):
        out.append(f"{y}-{m:02d}")
        m += 1
        if m == 13:
            y += 1
            m = 1
    return out


def rel_month(month: str, base: str = EVENT_MONTH) -> int:
    y, m = map(int, month.split("-"))
    by, bm = map(int, base.split("-"))
    return (y - by) * 12 + (m - bm)


def normal_pvalue(t: float) -> float:
    if not math.isfinite(t):
        return math.nan
    return math.erfc(abs(t) / math.sqrt(2.0))


def clean_count(s: pd.Series) -> pd.Series:
    return pd.to_numeric(
        s.astype("string").str.replace(",", "", regex=False).str.strip().replace({"": pd.NA}),
        errors="coerce",
    )


def read_panel() -> pd.DataFrame:
    df = pd.read_csv(INPUT, encoding="utf-8-sig")
    for col in ["opc_new", "all_llc_new", "placebo_new"]:
        df[col] = clean_count(df[col])
    df = df[df["city"] == "深圳"].copy()
    df["date"] = pd.to_datetime(df["year_month"] + "-01")
    df["post"] = (df["year_month"] >= EVENT_MONTH).astype(int)
    df["rel_month"] = df["year_month"].map(rel_month)
    df["valid_opc_all"] = df["opc_new"].notna() & df["all_llc_new"].notna() & (df["all_llc_new"] > 0)
    df["opc_share"] = df["opc_new"] / df["all_llc_new"]
    df.loc[~df["valid_opc_all"], "opc_share"] = np.nan
    df["asinh_opc"] = np.arcsinh(df["opc_new"])
    df["is_high"] = (df["opc_tier"] == "high").astype(int)
    df["is_low"] = (df["opc_tier"] == "low").astype(int)
    return df


def industry_summary(df: pd.DataFrame) -> pd.DataFrame:
    pre = df[(df["year_month"] >= PRE_START) & (df["year_month"] <= PRE_END)]
    post = df[df["year_month"] >= EVENT_MONTH]
    rows: list[dict[str, object]] = []
    for industry, g in df.groupby("industry", sort=True):
        gp = pre[pre["industry"] == industry]
        gpost = post[post["industry"] == industry]
        valid = g[g["valid_opc_all"]]
        pre_valid = gp[gp["valid_opc_all"]]
        rows.append(
            {
                "industry": industry,
                "opc_tier": g["opc_tier"].iloc[0],
                "rows": len(g),
                "valid_months": int(g["valid_opc_all"].sum()),
                "pre_valid_months": int(gp["valid_opc_all"].sum()),
                "post_valid_months": int(gpost["valid_opc_all"].sum()),
                "pre_opc_share": float(pre_valid["opc_share"].mean()) if len(pre_valid) else math.nan,
                "mean_opc_share": float(valid["opc_share"].mean()) if len(valid) else math.nan,
                "mean_opc_new": float(valid["opc_new"].mean()) if len(valid) else math.nan,
                "mean_all_llc_new": float(valid["all_llc_new"].mean()) if len(valid) else math.nan,
            }
        )
    out = pd.DataFrame(rows)
    out["near_complete_sample"] = (
        (out["valid_months"] >= 60)
        & (out["pre_valid_months"] >= 30)
        & (out["post_valid_months"] >= 20)
        & out["pre_opc_share"].notna()
    )
    out["strict_balanced_sample"] = out["valid_months"].eq(65) & out["pre_opc_share"].notna()
    return out


def attach_exposure(df: pd.DataFrame, summary: pd.DataFrame, industries: Iterable[str]) -> pd.DataFrame:
    keep = summary[summary["industry"].isin(set(industries))].copy()
    mean = keep["pre_opc_share"].mean()
    sd = keep["pre_opc_share"].std(ddof=0)
    if not math.isfinite(sd) or sd == 0:
        raise ValueError("Exposure standard deviation is zero or missing.")
    keep["exposure_z"] = (keep["pre_opc_share"] - mean) / sd
    cols = ["industry", "pre_opc_share", "exposure_z"]
    out = df.merge(keep[cols], on="industry", how="inner")
    out["post_x_exposure_z"] = out["post"] * out["exposure_z"]
    out["post_x_high"] = out["post"] * out["is_high"]
    return out


@dataclass
class OLSResult:
    names: list[str]
    beta: np.ndarray
    se_cluster: np.ndarray
    t_cluster: np.ndarray
    p_norm: np.ndarray
    n_obs: int
    n_clusters: int
    rank: int
    r2: float
    fitted: np.ndarray
    resid: np.ndarray
    x: np.ndarray
    y: np.ndarray


def build_design(df: pd.DataFrame, covariates: list[str], fe_vars: list[str]) -> tuple[np.ndarray, list[str]]:
    parts = [np.ones((len(df), 1), dtype=float)]
    names = ["Intercept"]
    for cov in covariates:
        parts.append(df[[cov]].to_numpy(dtype=float))
        names.append(cov)
    for fe in fe_vars:
        cats = sorted(df[fe].astype(str).unique())
        for cat in cats[1:]:
            parts.append((df[fe].astype(str).to_numpy() == cat).astype(float).reshape(-1, 1))
            names.append(f"{fe}={cat}")
    return np.hstack(parts), names


def fit_ols(
    df: pd.DataFrame,
    outcome: str,
    covariates: list[str],
    fe_vars: list[str],
    cluster_var: str,
) -> OLSResult:
    use_cols = [outcome, cluster_var] + covariates + fe_vars
    d = df.dropna(subset=use_cols).copy()
    y = d[outcome].to_numpy(dtype=float)
    x, names = build_design(d, covariates, fe_vars)
    beta, *_ = np.linalg.lstsq(x, y, rcond=None)
    fitted = x @ beta
    resid = y - fitted
    xtx_inv = np.linalg.pinv(x.T @ x)
    clusters = d[cluster_var].astype(str).to_numpy()
    unique_clusters = sorted(set(clusters))
    meat = np.zeros((x.shape[1], x.shape[1]), dtype=float)
    for c in unique_clusters:
        mask = clusters == c
        xu = x[mask].T @ resid[mask]
        meat += np.outer(xu, xu)
    n = len(y)
    k = int(np.linalg.matrix_rank(x))
    g = len(unique_clusters)
    scale = (g / (g - 1)) * ((n - 1) / max(n - k, 1)) if g > 1 else 1.0
    vcov = scale * xtx_inv @ meat @ xtx_inv
    se = np.sqrt(np.maximum(np.diag(vcov), 0))
    t = np.divide(beta, se, out=np.full_like(beta, np.nan), where=se > 0)
    p = np.array([normal_pvalue(v) for v in t])
    sst = float(((y - y.mean()) ** 2).sum())
    r2 = 1.0 - float((resid**2).sum()) / sst if sst > 0 else math.nan
    return OLSResult(names, beta, se, t, p, n, g, k, r2, fitted, resid, x, y)


def coef_row(
    result: OLSResult,
    term: str,
    spec: str,
    outcome: str,
    sample: str,
    target_desc: str,
    wild_p: float,
    perm_p: float,
) -> dict[str, object]:
    idx = result.names.index(term)
    coef = float(result.beta[idx])
    row = {
        "sample": sample,
        "spec": spec,
        "outcome": outcome,
        "term": term,
        "target_desc": target_desc,
        "coef": coef,
        "se_cluster_industry": float(result.se_cluster[idx]),
        "t_cluster": float(result.t_cluster[idx]),
        "p_norm_cluster": float(result.p_norm[idx]),
        "p_wild_cluster": wild_p,
        "p_permutation": perm_p,
        "n_obs": result.n_obs,
        "n_clusters": result.n_clusters,
        "rank": result.rank,
        "r2": result.r2,
        "effect_pp": coef * 100 if outcome == "opc_share" else math.nan,
        "asinh_approx_pct": (math.exp(coef) - 1) * 100 if outcome == "asinh_opc" else math.nan,
    }
    return row


def wild_cluster_pvalue(
    df: pd.DataFrame,
    outcome: str,
    term: str,
    covariates: list[str],
    fe_vars: list[str],
    cluster_var: str,
    rng: np.random.Generator,
    iters: int = BOOT_ITERS,
) -> float:
    full = fit_ols(df, outcome, covariates, fe_vars, cluster_var)
    if term not in full.names:
        return math.nan
    term_idx = full.names.index(term)
    obs_t = abs(float(full.t_cluster[term_idx]))
    restricted_cov = [c for c in covariates if c != term]
    use_cols = [outcome, cluster_var] + covariates + fe_vars
    d = df.dropna(subset=use_cols).copy()
    y = d[outcome].to_numpy(dtype=float)
    x0, _ = build_design(d, restricted_cov, fe_vars)
    b0, *_ = np.linalg.lstsq(x0, y, rcond=None)
    fitted0 = x0 @ b0
    resid0 = y - fitted0
    clusters = d[cluster_var].astype(str).to_numpy()
    unique_clusters = np.array(sorted(set(clusters)))
    hits = 0
    for _ in range(iters):
        signs = rng.choice(np.array([-1.0, 1.0]), size=len(unique_clusters))
        sign_map = dict(zip(unique_clusters, signs))
        y_star = fitted0 + resid0 * np.array([sign_map[c] for c in clusters])
        d_star = d.copy()
        d_star[outcome] = y_star
        fit_star = fit_ols(d_star, outcome, covariates, fe_vars, cluster_var)
        t_star = abs(float(fit_star.t_cluster[term_idx]))
        if math.isfinite(t_star) and t_star >= obs_t:
            hits += 1
    return (hits + 1) / (iters + 1)


def permutation_pvalue(
    df: pd.DataFrame,
    outcome: str,
    term: str,
    treatment: str,
    covariates: list[str],
    fe_vars: list[str],
    cluster_var: str,
    rng: np.random.Generator,
    iters: int = PERM_ITERS,
) -> float:
    fit = fit_ols(df, outcome, covariates, fe_vars, cluster_var)
    if term not in fit.names:
        return math.nan
    idx = fit.names.index(term)
    obs = abs(float(fit.beta[idx]))
    industries = sorted(df["industry"].unique())
    if treatment == "exposure_z":
        values = df.groupby("industry")["exposure_z"].first().reindex(industries).to_numpy()
    elif treatment == "high":
        values = df.groupby("industry")["is_high"].first().reindex(industries).to_numpy()
    else:
        return math.nan
    hits = 0
    for _ in range(iters):
        perm = rng.permutation(values)
        mapping = dict(zip(industries, perm))
        d = df.copy()
        if treatment == "exposure_z":
            d["_perm_treatment"] = d["industry"].map(mapping)
            d[term] = d["post"] * d["_perm_treatment"]
        else:
            d["_perm_treatment"] = d["industry"].map(mapping)
            d[term] = d["post"] * d["_perm_treatment"]
        pfit = fit_ols(d, outcome, covariates, fe_vars, cluster_var)
        coef = abs(float(pfit.beta[pfit.names.index(term)]))
        if math.isfinite(coef) and coef >= obs:
            hits += 1
    return (hits + 1) / (iters + 1)


def run_did_specs(df: pd.DataFrame, summary: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    rng = np.random.default_rng(RANDOM_SEED)
    sample_defs = {
        "near_complete_13": summary.loc[summary["near_complete_sample"], "industry"].tolist(),
        "strict_balanced_12": summary.loc[summary["strict_balanced_sample"], "industry"].tolist(),
    }
    outcomes = ["opc_share", "asinh_opc"]
    for sample, industries in sample_defs.items():
        d0 = attach_exposure(df, summary, industries)
        d0 = d0[d0["valid_opc_all"]].copy()
        specs = [
            ("continuous_exposure", "post_x_exposure_z", "exposure_z", d0, "Post x 1 SD pre-2021-2023 OPC share"),
            ("high_vs_all", "post_x_high", "high", d0, "Post x high-tier industry"),
            (
                "high_vs_low_only",
                "post_x_high",
                "high",
                d0[d0["opc_tier"].isin(["high", "low"])].copy(),
                "Post x high-tier industry; low-tier industries only as controls",
            ),
        ]
        for spec, term, treatment, d, desc in specs:
            if d["industry"].nunique() < 4:
                continue
            covariates = [term]
            fe_vars = ["industry", "year_month"]
            for outcome in outcomes:
                fit = fit_ols(d, outcome, covariates, fe_vars, "industry")
                wild_p = wild_cluster_pvalue(d, outcome, term, covariates, fe_vars, "industry", rng)
                perm_p = permutation_pvalue(d, outcome, term, treatment, covariates, fe_vars, "industry", rng)
                rows.append(coef_row(fit, term, spec, outcome, sample, desc, wild_p, perm_p))
    return pd.DataFrame(rows)


def run_event_study(df: pd.DataFrame, summary: pd.DataFrame, sample_name: str = "near_complete_13") -> pd.DataFrame:
    industries = summary.loc[summary["near_complete_sample"], "industry"].tolist()
    if sample_name == "strict_balanced_12":
        industries = summary.loc[summary["strict_balanced_sample"], "industry"].tolist()
    d = attach_exposure(df, summary, industries)
    d = d[d["valid_opc_all"]].copy()
    rels = sorted(r for r in d["rel_month"].unique() if r != BASELINE_REL_MONTH)
    covariates: list[str] = []
    rel_to_name: dict[int, str] = {}
    for r in rels:
        prefix = "m" if r < 0 else "p"
        name = f"event_{prefix}{abs(int(r))}_x_exposure_z"
        d[name] = (d["rel_month"].eq(r).astype(int) * d["exposure_z"]).astype(float)
        rel_to_name[int(r)] = name
        covariates.append(name)
    rows: list[dict[str, object]] = []
    for outcome in ["opc_share", "asinh_opc"]:
        fit = fit_ols(d, outcome, covariates, ["industry", "year_month"], "industry")
        for r, name in rel_to_name.items():
            idx = fit.names.index(name)
            coef = float(fit.beta[idx])
            rows.append(
                {
                    "sample": sample_name,
                    "outcome": outcome,
                    "rel_month": r,
                    "calendar_month": add_months(EVENT_MONTH, r),
                    "baseline_month": add_months(EVENT_MONTH, BASELINE_REL_MONTH),
                    "coef": coef,
                    "se_cluster_industry": float(fit.se_cluster[idx]),
                    "t_cluster": float(fit.t_cluster[idx]),
                    "p_norm_cluster": float(fit.p_norm[idx]),
                    "effect_pp": coef * 100 if outcome == "opc_share" else math.nan,
                    "asinh_approx_pct": (math.exp(coef) - 1) * 100 if outcome == "asinh_opc" else math.nan,
                    "n_obs": fit.n_obs,
                    "n_clusters": fit.n_clusters,
                }
            )
    return pd.DataFrame(rows)


def add_months(month: str, offset: int) -> str:
    y, m = map(int, month.split("-"))
    idx = y * 12 + (m - 1) + offset
    return f"{idx // 12}-{idx % 12 + 1:02d}"


def grouped_timeseries(df: pd.DataFrame, summary: pd.DataFrame) -> pd.DataFrame:
    industries = summary.loc[summary["near_complete_sample"], "industry"].tolist()
    d = attach_exposure(df, summary, industries)
    d = d[d["valid_opc_all"]].copy()
    exposure = d.groupby("industry")["exposure_z"].first()
    labels = pd.qcut(exposure.rank(method="first"), 3, labels=["low_exposure", "mid_exposure", "high_exposure"])
    mapping = labels.to_dict()
    d["exposure_group"] = d["industry"].map(mapping)
    out = (
        d.groupby(["year_month", "exposure_group"], observed=False)
        .agg(opc_share=("opc_share", "mean"), opc_new=("opc_new", "sum"), all_llc_new=("all_llc_new", "sum"), industries=("industry", "nunique"))
        .reset_index()
    )
    out["opc_share_pp"] = out["opc_share"] * 100
    return out


def write_svg_line(
    data: pd.DataFrame,
    out: Path,
    title: str,
    x_col: str,
    y_col: str,
    group_col: str | None = None,
    event_x: str | int | None = None,
    y_label: str = "",
) -> None:
    width, height = 980, 540
    margin = {"left": 70, "right": 170, "top": 55, "bottom": 65}
    plot_w = width - margin["left"] - margin["right"]
    plot_h = height - margin["top"] - margin["bottom"]
    d = data.dropna(subset=[x_col, y_col]).copy()
    if d.empty:
        out.write_text("<svg></svg>", encoding="utf-8")
        return
    if np.issubdtype(d[x_col].dtype, np.number):
        x_values = sorted(d[x_col].unique())
        x_to_num = {x: float(x) for x in x_values}
        x_min, x_max = min(x_values), max(x_values)
        def sx(x: object) -> float:
            return margin["left"] + (float(x) - x_min) / (x_max - x_min) * plot_w if x_max != x_min else margin["left"] + plot_w / 2
    else:
        x_values = sorted(d[x_col].astype(str).unique())
        x_to_num = {x: i for i, x in enumerate(x_values)}
        def sx(x: object) -> float:
            idx = x_to_num[str(x)]
            return margin["left"] + idx / max(len(x_values) - 1, 1) * plot_w
    y_min = float(d[y_col].min())
    y_max = float(d[y_col].max())
    pad = (y_max - y_min) * 0.12 if y_max > y_min else 1.0
    y_min -= pad
    y_max += pad
    if y_min > 0:
        y_min = 0.0
    def sy(y: float) -> float:
        return margin["top"] + (y_max - y) / (y_max - y_min) * plot_h
    colors = ["#2563eb", "#059669", "#dc2626", "#7c3aed", "#ea580c"]
    groups = [None] if group_col is None else list(d[group_col].dropna().astype(str).unique())
    groups = sorted(groups, key=lambda x: str(x))
    svg: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{margin["left"]}" y="30" font-family="Arial, sans-serif" font-size="20" font-weight="700">{html.escape(title)}</text>',
        f'<line x1="{margin["left"]}" y1="{margin["top"] + plot_h}" x2="{margin["left"] + plot_w}" y2="{margin["top"] + plot_h}" stroke="#111827" stroke-width="1"/>',
        f'<line x1="{margin["left"]}" y1="{margin["top"]}" x2="{margin["left"]}" y2="{margin["top"] + plot_h}" stroke="#111827" stroke-width="1"/>',
    ]
    for frac in np.linspace(0, 1, 6):
        y_val = y_min + (y_max - y_min) * frac
        y = sy(y_val)
        svg.append(f'<line x1="{margin["left"]}" y1="{y:.2f}" x2="{margin["left"] + plot_w}" y2="{y:.2f}" stroke="#e5e7eb"/>')
        svg.append(f'<text x="{margin["left"] - 8}" y="{y + 4:.2f}" text-anchor="end" font-family="Arial" font-size="11" fill="#374151">{y_val:.1f}</text>')
    tick_idx = np.linspace(0, len(x_values) - 1, min(9, len(x_values))).round().astype(int)
    for i in sorted(set(tick_idx)):
        xv = x_values[i]
        x = sx(xv)
        label = str(xv)
        svg.append(f'<line x1="{x:.2f}" y1="{margin["top"] + plot_h}" x2="{x:.2f}" y2="{margin["top"] + plot_h + 5}" stroke="#111827"/>')
        svg.append(f'<text x="{x:.2f}" y="{margin["top"] + plot_h + 22}" text-anchor="middle" font-family="Arial" font-size="11" fill="#374151">{html.escape(label)}</text>')
    if event_x is not None:
        try:
            x_event = sx(event_x)
            svg.append(f'<line x1="{x_event:.2f}" y1="{margin["top"]}" x2="{x_event:.2f}" y2="{margin["top"] + plot_h}" stroke="#991b1b" stroke-width="1.5" stroke-dasharray="5 4"/>')
            svg.append(f'<text x="{x_event + 5:.2f}" y="{margin["top"] + 15}" font-family="Arial" font-size="12" fill="#991b1b">2024-07</text>')
        except Exception:
            pass
    for gi, group in enumerate(groups):
        sub = d if group_col is None else d[d[group_col].astype(str) == str(group)]
        sub = sub.sort_values(x_col)
        pts = " ".join(f'{sx(x):.2f},{sy(float(y)):.2f}' for x, y in zip(sub[x_col], sub[y_col]))
        color = colors[gi % len(colors)]
        svg.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"/>')
        for x, y in zip(sub[x_col], sub[y_col]):
            svg.append(f'<circle cx="{sx(x):.2f}" cy="{sy(float(y)):.2f}" r="2.4" fill="{color}"/>')
        if group_col is not None:
            lx = margin["left"] + plot_w + 25
            ly = margin["top"] + 22 + gi * 22
            svg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx + 22}" y2="{ly}" stroke="{color}" stroke-width="2.5"/>')
            svg.append(f'<text x="{lx + 30}" y="{ly + 4}" font-family="Arial" font-size="12" fill="#111827">{html.escape(str(group))}</text>')
    svg.append(f'<text x="18" y="{margin["top"] + plot_h / 2}" transform="rotate(-90 18 {margin["top"] + plot_h / 2})" text-anchor="middle" font-family="Arial" font-size="13" fill="#111827">{html.escape(y_label)}</text>')
    svg.append("</svg>")
    out.write_text("\n".join(svg), encoding="utf-8")


def write_event_svg(event: pd.DataFrame, out: Path, outcome: str) -> None:
    d = event[event["outcome"] == outcome].copy()
    d["coef_plot"] = d["effect_pp"] if outcome == "opc_share" else d["asinh_approx_pct"]
    y_label = "pp per 1 SD exposure" if outcome == "opc_share" else "% per 1 SD exposure"
    write_svg_line(
        d,
        out,
        f"Event Study: {outcome}, Shenzhen Industry Exposure",
        "rel_month",
        "coef_plot",
        None,
        event_x=0,
        y_label=y_label,
    )


def write_report(summary: pd.DataFrame, did: pd.DataFrame, event: pd.DataFrame, ts: pd.DataFrame) -> None:
    best = did[(did["sample"] == "near_complete_13") & (did["spec"] == "continuous_exposure") & (did["outcome"] == "opc_share")].iloc[0]
    high = did[(did["sample"] == "near_complete_13") & (did["spec"] == "high_vs_all") & (did["outcome"] == "opc_share")].iloc[0]
    pre_event = event[(event["outcome"] == "opc_share") & (event["rel_month"] < 0)]
    post_event = event[(event["outcome"] == "opc_share") & (event["rel_month"] >= 0)]
    lines = [
        "# Shenzhen Within-City Industry Exposure DID",
        "",
        "## Design",
        "",
        "- Unit: Shenzhen industry x month.",
        "- Shock: 2024-07 new Company Law implementation.",
        "- Main treatment intensity: pre-reform industry OPC saturation, mean opc_new / all_llc_new over 2021-2023.",
        "- Main model: outcome ~ Post2024-07 x exposure + industry FE + month FE.",
        "- Inference is diagnostic only: one city and 12-13 industry clusters are too few for publication-grade standard errors.",
        "",
        "## Data Status",
        "",
        f"- Source: `{INPUT}`.",
        f"- Near-complete sample: {int(summary['near_complete_sample'].sum())} industries.",
        f"- Strict balanced sample: {int(summary['strict_balanced_sample'].sum())} industries.",
        "- Industries with large missing blocks are excluded from this pilot automatically.",
        "",
        "## Main Readout",
        "",
        f"- Continuous exposure, `opc_share`: coefficient = {best['coef']:.4f}, i.e. {best['effect_pp']:.2f} pp per 1 SD higher pre-reform OPC saturation; wild-cluster p = {best['p_wild_cluster']:.3f}, permutation p = {best['p_permutation']:.3f}.",
        f"- High-tier vs all lower tiers, `opc_share`: coefficient = {high['coef']:.4f}, i.e. {high['effect_pp']:.2f} pp; wild-cluster p = {high['p_wild_cluster']:.3f}, permutation p = {high['p_permutation']:.3f}.",
        f"- Event-study pre coefficients: mean = {pre_event['effect_pp'].mean():.2f} pp, mean absolute = {pre_event['effect_pp'].abs().mean():.2f} pp.",
        f"- Event-study post coefficients: mean = {post_event['effect_pp'].mean():.2f} pp, mean absolute = {post_event['effect_pp'].abs().mean():.2f} pp.",
        "",
        "## Files",
        "",
        "- `industry_exposure_summary.csv`",
        "- `did_results.csv`",
        "- `event_study_exposure.csv`",
        "- `opc_share_by_exposure_group.csv`",
        "- `opc_share_by_exposure_group.svg`",
        "- `event_study_opc_share.svg`",
        "- `event_study_asinh_opc.svg`",
        "",
        "## Bottom Line",
        "",
        "This is a useful diagnostic pilot, not a final design. In the current Shenzhen-only file, the continuous exposure result on opc_share is negative and not statistically persuasive; the high-tier binary result is positive but also not statistically persuasive under wild-cluster and permutation checks. The strongest current interpretation is no clean city-internal DID pulse yet. The next useful step is to finish the remaining Shenzhen low-industry cells or expand to other cities so month shocks and industry shocks can be separated more credibly.",
        "",
    ]
    (OUT / "shenzhen_within_city_did_report.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    df = read_panel()
    summary = industry_summary(df)
    summary.to_csv(OUT / "industry_exposure_summary.csv", index=False, encoding="utf-8-sig")

    did = run_did_specs(df, summary)
    did.to_csv(OUT / "did_results.csv", index=False, encoding="utf-8-sig")

    event = run_event_study(df, summary, "near_complete_13")
    event.to_csv(OUT / "event_study_exposure.csv", index=False, encoding="utf-8-sig")

    ts = grouped_timeseries(df, summary)
    ts.to_csv(OUT / "opc_share_by_exposure_group.csv", index=False, encoding="utf-8-sig")
    write_svg_line(
        ts,
        OUT / "opc_share_by_exposure_group.svg",
        "Shenzhen OPC Share by Pre-Reform Exposure Tercile",
        "year_month",
        "opc_share_pp",
        "exposure_group",
        event_x=EVENT_MONTH,
        y_label="OPC share (%)",
    )
    write_event_svg(event, OUT / "event_study_opc_share.svg", "opc_share")
    write_event_svg(event, OUT / "event_study_asinh_opc.svg", "asinh_opc")
    write_report(summary, did, event, ts)

    print(f"wrote {OUT}")
    print(did[["sample", "spec", "outcome", "coef", "effect_pp", "asinh_approx_pct", "p_wild_cluster", "p_permutation", "n_obs", "n_clusters"]].to_string(index=False))


if __name__ == "__main__":
    main()
