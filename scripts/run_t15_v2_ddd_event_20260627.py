#!/usr/bin/env python3
"""Run staggered DDD and event-study diagnostics for the T15 v2 panel."""

from __future__ import annotations

from dataclasses import dataclass
from itertools import permutations
from pathlib import Path
import math
import re
from typing import Iterable

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data_fill" / "T15_v2_分组口径_软件业新设_取数表_2024-01至2026-05.csv"
OUT = ROOT / "results" / "t15_v2_ddd_event_20260627"

COUNT_COLS = ["sw_all_new", "sw_opc_new", "placebo_nonai_opc_new"]
FOCUS_DISTRICTS = ["南山区", "龙岗区", "龙华区", "福田区", "宝安区", "罗湖区"]

DISTRICT_EN = {
    "南山区": "Nanshan",
    "龙岗区": "Longgang",
    "龙华区": "Longhua",
    "福田区": "Futian",
    "宝安区": "Baoan",
    "罗湖区": "Luohu",
}


@dataclass(frozen=True)
class Timing:
    status: str
    post_month: str | None
    evidence: str
    confidence: str
    source_url: str | None = None


FOCUS_TIMING: dict[str, Timing] = {
    "龙岗区": Timing(
        status="treated",
        post_month="2024-07",
        evidence="区政府2024-07-03落款行动方案附件发布首批龙岗区“城市+AI”应用场景推进清单，40个场景；网页发布时间2024-07-11，月度处理按落款/清单月2024-07。",
        confidence="high",
        source_url="https://www.lg.gov.cn/xxgk/zwgk/tzgg/content/post_11419824.html",
    ),
    "南山区": Timing(
        status="treated",
        post_month="2025-03",
        evidence="2024-06只是人工智能场景应用“揭榜挂帅”项目建议征集和25个征集方向；正式2025年人工智能场景应用示范“揭榜挂帅”项目榜单首批于2025-03-26发布，10项榜单需求。",
        confidence="medium_high",
        source_url="https://www.szns.gov.cn/xxgk/qzfxxgkml/tzgg/content/post_12089320.html",
    ),
    "龙华区": Timing(
        status="treated",
        post_month="2026-01",
        evidence="龙华区2026年第一批应用场景项目清单于2026-01-29发布，需求清单90项、能力清单60项；但口径是混合应用场景，不是纯AI，且样本只剩2026-01至2026-05短post。",
        confidence="medium_low",
        source_url="https://www.szlhq.gov.cn/lhtztgqyfwzx/gkmlpt/content/12/12623/post_12623917.html",
    ),
    "福田区": Timing(
        status="control",
        post_month=None,
        evidence="2025-02-26发布的是梅林街道首批24个“AI+城市治理”场景，属于街道/平台试点，不是全区正式AI清单；主回归按control，敏感性需留意2025后污染。",
        confidence="medium",
        source_url="https://www.szft.gov.cn/ftxx/xwdt/tpxw/content/post_12049147.html",
    ),
    "宝安区": Timing(
        status="control",
        post_month=None,
        evidence="2025-11-30前海-宝安“宝景创享”发布机会/能力清单，超500项，但为混合场景且非纯AI区级清单；主回归按control。",
        confidence="medium",
        source_url="https://fgw.sz.gov.cn/ztzl/qtztzl/szscjmyjjfzzhfwpt/xwdt/cyfz/content/post_12549920.html",
    ),
    "罗湖区": Timing(
        status="control",
        post_month=None,
        evidence="2024年计划执行报告提及发布49类“AI+”大模型应用场景，但目前缺首次正式发布页、完整清单和精确月份；主回归暂按control，另跑no_luohu敏感性。",
        confidence="low",
        source_url="https://www.szlh.gov.cn/zwfw/yshj/cyghhbj/content/post_12063509.html",
    ),
}


OTHER_TIMING: dict[tuple[str, str], Timing] = {
    ("广州", "黄埔区"): Timing(
        "treated",
        "2024-03",
        "本地strict-clean审查表已核为2024-03-05黄埔/广州开发区首批人工智能赋能新型工业化应用场景清单。",
        "high_local_verified",
        "https://www.hp.gov.cn/xwzx/tzgg/qtgg/content/post_9523559.html",
    ),
    ("广州", "天河区"): Timing(
        "treated",
        "2025-04",
        "note为AI揭榜挂帅；本地政策库记为2025-04-25天河区AI应用场景揭榜挂帅线索，2025全国AI冲击污染。",
        "medium_low_local",
        "https://www.thnet.gov.cn/thdt/mtjj/content/post_10234557.html",
    ),
    ("广州", "海珠区"): Timing(
        "treated",
        "2026-03",
        "本地政策库记为2026-03-31海珠区政府侧人工智能场景机会清单第一批，post窗口很短。",
        "medium_high_local",
        "https://www.haizhu.gov.cn/gzhzpzhlw/gkmlpt/content/10/10722/post_10722913.html",
    ),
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
    df["complete_counts"] = df[COUNT_COLS].notna().all(axis=1)
    df["opc_share"] = df["sw_opc_new"] / df["sw_all_new"]
    df.loc[df["sw_all_new"] <= 0, "opc_share"] = np.nan
    return df


def infer_other_timing(city: str, district: str, role: str, note: str) -> Timing:
    if (city, district) in OTHER_TIMING:
        return OTHER_TIMING[(city, district)]
    if city == "深圳" and district in FOCUS_TIMING:
        return FOCUS_TIMING[district]
    note_text = str(note)
    if "无early strict clean" in note_text or "无AI场景清单" in note_text:
        return Timing("control", None, f"note列标记：{note_text}", "low_note_only")
    if "扩省新增" in note_text or "dose policy pending" in note_text:
        return Timing("control", None, f"note列标记待核：{note_text}", "pending_low")
    if "市级聚合控制组" in note_text or "扩市新增" in note_text:
        return Timing("control", None, f"note列为市级/聚合控制，若后续发现区县clean event需拆分：{note_text}", "low_note_only")
    if role == "treated":
        return Timing("treated_uncertain", None, f"note列标为treated但未在本轮公开核验：{note_text}", "uncertain")
    return Timing("control", None, f"note列未给出可编码区级正式AI清单：{note_text}", "uncertain")


def write_treatment_table(df: pd.DataFrame) -> pd.DataFrame:
    units = (
        df.groupby(["city", "district", "role", "note"], dropna=False)
        .agg(
            rows=("year_month", "size"),
            complete_months=("complete_counts", "sum"),
            first_month=("month_id", "min"),
            last_month=("month_id", "max"),
        )
        .reset_index()
    )
    rows: list[dict[str, object]] = []
    for _, r in units.iterrows():
        timing = infer_other_timing(r["city"], r["district"], r["role"], r["note"])
        rows.append(
            {
                "city": r["city"],
                "district": r["district"],
                "csv_role": r["role"],
                "assigned_status": timing.status,
                "post_start_month": timing.post_month or "",
                "evidence": timing.evidence,
                "confidence": timing.confidence,
                "source_url": timing.source_url or "",
                "note": r["note"],
                "complete_months": int(r["complete_months"]),
                "first_month": r["first_month"],
                "last_month": r["last_month"],
            }
        )
    out = pd.DataFrame(rows)
    out.to_csv(OUT / "treatment_timing_table.csv", index=False, encoding="utf-8-sig")
    focus = out[(out["city"] == "深圳") & out["district"].isin(FOCUS_DISTRICTS)].copy()
    focus.to_csv(OUT / "treatment_timing_filled_shenzhen.csv", index=False, encoding="utf-8-sig")
    return out


def assignment_series(districts: Iterable[str], assignment: dict[str, str | None]) -> pd.Series:
    return pd.Series({d: assignment.get(d) for d in districts}, dtype="object")


def focus_assignment(districts: Iterable[str], treated_subset: Iterable[str] | None = None) -> dict[str, str | None]:
    subset = set(treated_subset) if treated_subset is not None else set(FOCUS_TIMING)
    out: dict[str, str | None] = {}
    for district in districts:
        timing = FOCUS_TIMING.get(district)
        out[district] = timing.post_month if timing and timing.status == "treated" and district in subset else None
    return out


def build_long_counts(
    df: pd.DataFrame,
    districts: list[str],
    assignment: dict[str, str | None],
    start: str = "2024-01",
    end: str = "2026-05",
) -> pd.DataFrame:
    d = df[
        df["complete_counts"]
        & df["district"].isin(districts)
        & (df["month_id"] >= start)
        & (df["month_id"] <= end)
    ].copy()

    rows: list[pd.DataFrame] = []
    for industry, col, software in [
        ("software", "sw_opc_new", 1),
        ("wholesale", "placebo_nonai_opc_new", 0),
    ]:
        sub = d[["district", "month_id", "date", col]].rename(columns={col: "opc"}).copy()
        sub["industry"] = industry
        sub["software"] = software
        rows.append(sub)
    long = pd.concat(rows, ignore_index=True)
    long["post_start_month"] = long["district"].map(assignment)
    long["post_start_date"] = pd.to_datetime(long["post_start_month"] + "-01", errors="coerce")
    long["treated"] = long["post_start_date"].notna().astype(int)
    long["post"] = ((long["treated"] == 1) & (long["date"] >= long["post_start_date"])).astype(int)
    long["treated_post"] = long["treated"] * long["post"]
    long["ddd"] = long["treated_post"] * long["software"]
    long["asinh_opc"] = np.arcsinh(long["opc"])
    long["dm_fe"] = long["district"] + "_" + long["month_id"]
    long["im_fe"] = long["industry"] + "_" + long["month_id"]
    long["di_fe"] = long["district"] + "_" + long["industry"]
    long["district_en"] = long["district"].map(DISTRICT_EN).fillna(long["district"])
    return long


def build_share_panel(
    df: pd.DataFrame,
    districts: list[str],
    assignment: dict[str, str | None],
    start: str = "2024-01",
    end: str = "2026-05",
) -> pd.DataFrame:
    d = df[
        df["complete_counts"]
        & df["district"].isin(districts)
        & (df["month_id"] >= start)
        & (df["month_id"] <= end)
    ].copy()
    d["post_start_month"] = d["district"].map(assignment)
    d["post_start_date"] = pd.to_datetime(d["post_start_month"] + "-01", errors="coerce")
    d["treated"] = d["post_start_date"].notna().astype(int)
    d["post"] = ((d["treated"] == 1) & (d["date"] >= d["post_start_date"])).astype(int)
    d["treated_post"] = d["treated"] * d["post"]
    d["district_en"] = d["district"].map(DISTRICT_EN).fillna(d["district"])
    return d


def fit_ols(
    data: pd.DataFrame,
    formula: str,
    coef_name: str,
    cluster_col: str = "district",
) -> tuple[object, dict[str, float | int]]:
    outcome = formula.split("~", 1)[0].strip()
    model_data = data.dropna(subset=[outcome, coef_name]).copy()
    result = smf.ols(formula, data=model_data).fit(
        cov_type="cluster",
        cov_kwds={"groups": model_data[cluster_col], "use_correction": True},
        use_t=True,
    )
    coef = result.params.get(coef_name, math.nan)
    out = {
        "n_obs": int(result.nobs),
        "n_clusters": int(model_data[cluster_col].nunique()),
        "coef": float(coef) if not pd.isna(coef) else math.nan,
        "cluster_se": float(result.bse.get(coef_name, math.nan)),
        "cluster_t": float(result.tvalues.get(coef_name, math.nan)),
        "cluster_p": float(result.pvalues.get(coef_name, math.nan)),
        "r2": float(result.rsquared),
    }
    return result, out


def fit_ddd_coef(data: pd.DataFrame) -> tuple[object, dict[str, float | int]]:
    return fit_ols(data, "asinh_opc ~ ddd + C(dm_fe) + C(im_fe) + C(di_fe)", "ddd")


def fit_share_coef(data: pd.DataFrame) -> tuple[object, dict[str, float | int]]:
    return fit_ols(data, "opc_share ~ treated_post + C(district) + C(month_id)", "treated_post")


def permutation_pvalue(
    df: pd.DataFrame,
    districts: list[str],
    post_months: list[str],
    fit_kind: str,
    observed_coef: float,
    start: str,
    end: str,
) -> tuple[float, pd.DataFrame]:
    rows: list[dict[str, object]] = []
    for treated_districts in permutations(districts, len(post_months)):
        assignment = {d: None for d in districts}
        for district, post_month in zip(treated_districts, post_months, strict=True):
            assignment[district] = post_month
        try:
            if fit_kind == "ddd":
                data = build_long_counts(df, districts, assignment, start=start, end=end)
                _, stats = fit_ddd_coef(data)
            elif fit_kind == "share":
                data = build_share_panel(df, districts, assignment, start=start, end=end)
                _, stats = fit_share_coef(data)
            else:
                raise ValueError(f"Unknown fit_kind: {fit_kind}")
            coef = stats["coef"]
        except Exception as exc:  # noqa: BLE001 - keep permutation audit complete.
            coef = math.nan
            rows.append(
                {
                    "fit_kind": fit_kind,
                    "assignment": ";".join(f"{d}:{assignment[d] or 'never'}" for d in districts),
                    "coef": coef,
                    "error": repr(exc),
                }
            )
            continue
        rows.append(
            {
                "fit_kind": fit_kind,
                "assignment": ";".join(f"{d}:{assignment[d] or 'never'}" for d in districts),
                "coef": coef,
                "error": "",
            }
        )
    dist = pd.DataFrame(rows)
    valid = dist["coef"].dropna()
    if valid.empty or pd.isna(observed_coef):
        p = math.nan
    else:
        p = float((valid.abs() >= abs(observed_coef)).mean())
    return p, dist


def run_regressions(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    specs = [
        {
            "spec": "primary_all6_staggered",
            "description": "All six filled Shenzhen districts; treated: Longgang 2024-07, Nanshan 2025-03, Longhua 2026-01; controls: Futian/Baoan/Luohu.",
            "districts": FOCUS_DISTRICTS,
            "assignment": focus_assignment(FOCUS_DISTRICTS),
            "post_months_for_permutation": ["2024-07", "2025-03", "2026-01"],
            "start": "2024-01",
            "end": "2026-05",
        },
        {
            "spec": "no_luohu_ambiguous_control",
            "description": "Drop Luohu because its 2024 work-plan report mentions 49 AI+ large-model scenes without a formal dated list.",
            "districts": ["南山区", "龙岗区", "龙华区", "福田区", "宝安区"],
            "assignment": focus_assignment(["南山区", "龙岗区", "龙华区", "福田区", "宝安区"]),
            "post_months_for_permutation": ["2024-07", "2025-03", "2026-01"],
            "start": "2024-01",
            "end": "2026-05",
        },
        {
            "spec": "early_strict_longgang_2024",
            "description": "2024 only, Longgang strict-clean event vs Futian/Baoan/Luohu.",
            "districts": ["龙岗区", "福田区", "宝安区", "罗湖区"],
            "assignment": {"龙岗区": "2024-07", "福田区": None, "宝安区": None, "罗湖区": None},
            "post_months_for_permutation": ["2024-07"],
            "start": "2024-01",
            "end": "2024-12",
        },
        {
            "spec": "early_strict_longgang_2024_no_luohu",
            "description": "2024 only, Longgang strict-clean event vs Futian/Baoan.",
            "districts": ["龙岗区", "福田区", "宝安区"],
            "assignment": {"龙岗区": "2024-07", "福田区": None, "宝安区": None},
            "post_months_for_permutation": ["2024-07"],
            "start": "2024-01",
            "end": "2024-12",
        },
    ]

    ddd_rows: list[dict[str, object]] = []
    share_rows: list[dict[str, object]] = []
    perm_rows: list[pd.DataFrame] = []
    for spec in specs:
        long = build_long_counts(df, spec["districts"], spec["assignment"], spec["start"], spec["end"])
        _, ddd_stats = fit_ddd_coef(long)
        ddd_perm_p, ddd_perm = permutation_pvalue(
            df,
            spec["districts"],
            spec["post_months_for_permutation"],
            fit_kind="ddd",
            observed_coef=float(ddd_stats["coef"]),
            start=spec["start"],
            end=spec["end"],
        )
        ddd_perm["spec"] = spec["spec"]
        perm_rows.append(ddd_perm)
        ddd_rows.append(
            {
                "spec": spec["spec"],
                "description": spec["description"],
                "outcome": "asinh_opc_count",
                "model": "DDD: district_month FE + industry_month FE + district_industry FE",
                "districts": "|".join(spec["districts"]),
                "assignment": ";".join(f"{k}:{v or 'never'}" for k, v in spec["assignment"].items()),
                "start": spec["start"],
                "end": spec["end"],
                "permutation_p": ddd_perm_p,
                "approx_pct_effect": (math.exp(float(ddd_stats["coef"])) - 1) * 100,
                **ddd_stats,
            }
        )

        share = build_share_panel(df, spec["districts"], spec["assignment"], spec["start"], spec["end"])
        _, share_stats = fit_share_coef(share)
        share_perm_p, share_perm = permutation_pvalue(
            df,
            spec["districts"],
            spec["post_months_for_permutation"],
            fit_kind="share",
            observed_coef=float(share_stats["coef"]),
            start=spec["start"],
            end=spec["end"],
        )
        share_perm["spec"] = spec["spec"]
        perm_rows.append(share_perm)
        share_rows.append(
            {
                "spec": spec["spec"],
                "description": spec["description"],
                "outcome": "software_opc_share",
                "model": "Software-only DID: district FE + month FE",
                "districts": "|".join(spec["districts"]),
                "assignment": ";".join(f"{k}:{v or 'never'}" for k, v in spec["assignment"].items()),
                "start": spec["start"],
                "end": spec["end"],
                "permutation_p": share_perm_p,
                "share_pp_effect": float(share_stats["coef"]) * 100,
                **share_stats,
            }
        )

    ddd_out = pd.DataFrame(ddd_rows)
    share_out = pd.DataFrame(share_rows)
    perm_out = pd.concat(perm_rows, ignore_index=True)
    ddd_out.to_csv(OUT / "ddd_results.csv", index=False, encoding="utf-8-sig")
    share_out.to_csv(OUT / "share_did_results.csv", index=False, encoding="utf-8-sig")
    perm_out.to_csv(OUT / "permutation_distributions.csv", index=False, encoding="utf-8-sig")
    return ddd_out, share_out, perm_out


def add_event_terms(data: pd.DataFrame, window: tuple[int, int], software_only: bool) -> tuple[pd.DataFrame, list[int], list[str]]:
    d = data.copy()
    d["rel_month"] = (
        (d["date"].dt.year - d["post_start_date"].dt.year) * 12
        + (d["date"].dt.month - d["post_start_date"].dt.month)
    )
    d.loc[d["treated"] == 0, "rel_month"] = np.nan
    rels = [r for r in range(window[0], window[1] + 1) if r != -1]
    names = []
    for r in rels:
        name = f"event_{'m' + str(abs(r)) if r < 0 else 'p' + str(r)}"
        if software_only:
            d[name] = ((d["treated"] == 1) & (d["rel_month"] == r)).astype(int)
        else:
            d[name] = ((d["treated"] == 1) & (d["software"] == 1) & (d["rel_month"] == r)).astype(int)
        names.append(name)
    return d, rels, names


def run_event_studies(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    districts = FOCUS_DISTRICTS
    assignment = focus_assignment(districts)
    window = (-6, 6)

    long = build_long_counts(df, districts, assignment)
    long_ev, rels, names = add_event_terms(long, window, software_only=False)
    formula = "asinh_opc ~ " + " + ".join(names) + " + C(dm_fe) + C(im_fe) + C(di_fe)"
    result = smf.ols(formula, data=long_ev).fit(
        cov_type="cluster",
        cov_kwds={"groups": long_ev["district"], "use_correction": True},
        use_t=True,
    )
    ddd_rows = []
    for r, name in zip(rels, names, strict=True):
        coef = result.params.get(name, math.nan)
        se = result.bse.get(name, math.nan)
        ddd_rows.append(
            {
                "rel_month": r,
                "coef": coef,
                "cluster_se": se,
                "cluster_p": result.pvalues.get(name, math.nan),
                "ci_low": coef - 1.96 * se,
                "ci_high": coef + 1.96 * se,
                "approx_pct_effect": (math.exp(coef) - 1) * 100 if not pd.isna(coef) else math.nan,
                "model": "DDD event study; omit rel_month=-1",
            }
        )
    ddd_event = pd.DataFrame(ddd_rows)
    ddd_event.to_csv(OUT / "ddd_event_study_asinh_opc.csv", index=False, encoding="utf-8-sig")

    share = build_share_panel(df, districts, assignment)
    share_ev, rels, names = add_event_terms(share, window, software_only=True)
    formula = "opc_share ~ " + " + ".join(names) + " + C(district) + C(month_id)"
    result = smf.ols(formula, data=share_ev).fit(
        cov_type="cluster",
        cov_kwds={"groups": share_ev["district"], "use_correction": True},
        use_t=True,
    )
    share_rows = []
    for r, name in zip(rels, names, strict=True):
        coef = result.params.get(name, math.nan)
        se = result.bse.get(name, math.nan)
        share_rows.append(
            {
                "rel_month": r,
                "coef": coef,
                "cluster_se": se,
                "cluster_p": result.pvalues.get(name, math.nan),
                "ci_low": coef - 1.96 * se,
                "ci_high": coef + 1.96 * se,
                "share_pp_effect": coef * 100 if not pd.isna(coef) else math.nan,
                "model": "Software share event study; omit rel_month=-1",
            }
        )
    share_event = pd.DataFrame(share_rows)
    share_event.to_csv(OUT / "share_event_study_opc_share.csv", index=False, encoding="utf-8-sig")
    return ddd_event, share_event


def write_data_quality(df: pd.DataFrame) -> None:
    filled = df[df["complete_counts"] & df["district"].isin(FOCUS_DISTRICTS)].copy()
    summary = (
        filled.groupby(["city", "district", "role", "note"])
        .agg(
            months=("month_id", "size"),
            first_month=("month_id", "min"),
            last_month=("month_id", "max"),
            sw_all_mean=("sw_all_new", "mean"),
            sw_opc_mean=("sw_opc_new", "mean"),
            placebo_mean=("placebo_nonai_opc_new", "mean"),
            opc_share_mean=("opc_share", "mean"),
            opc_share_min=("opc_share", "min"),
            opc_share_max=("opc_share", "max"),
        )
        .reset_index()
    )
    summary.to_csv(OUT / "filled_shenzhen_summary.csv", index=False, encoding="utf-8-sig")

    flags = filled[
        (filled["sw_opc_new"] > filled["sw_all_new"])
        | (filled["sw_all_new"] <= 0)
        | (filled["placebo_nonai_opc_new"] <= 5)
    ][
        [
            "city",
            "district",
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


def plot_event(event_df: pd.DataFrame, y_col: str, title: str, ylabel: str, filename: str) -> None:
    d = event_df.sort_values("rel_month")
    fig, ax = plt.subplots(figsize=(8.4, 4.8))
    ax.axhline(0, color="black", linewidth=1)
    ax.axvline(-0.5, color="#888888", linestyle="--", linewidth=1)
    ax.errorbar(
        d["rel_month"],
        d[y_col],
        yerr=1.96 * d["cluster_se"],
        marker="o",
        color="#1f77b4",
        ecolor="#86b6df",
        capsize=3,
        linewidth=1.8,
    )
    ax.set_title(title)
    ax.set_xlabel("Months relative to district policy month; rel=-1 omitted")
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.25)
    fig.tight_layout()
    fig.savefig(OUT / filename, dpi=180)
    plt.close(fig)


def plot_opc_share(df: pd.DataFrame) -> None:
    d = df[df["complete_counts"] & df["district"].isin(FOCUS_DISTRICTS)].copy()
    fig, ax = plt.subplots(figsize=(11, 5.8))
    for district, sub in d.sort_values("date").groupby("district"):
        ax.plot(
            sub["date"],
            sub["opc_share"],
            marker="o",
            linewidth=1.7,
            label=DISTRICT_EN.get(district, district),
        )
    ax.axvline(pd.Timestamp("2024-07-01"), color="black", linestyle="--", linewidth=1.2, label="Company Law / Longgang policy")
    ax.axvline(pd.Timestamp("2025-03-01"), color="#cc6677", linestyle=":", linewidth=1.2, label="Nanshan policy")
    ax.axvline(pd.Timestamp("2026-01-01"), color="#44aa99", linestyle=":", linewidth=1.2, label="Longhua policy")
    ax.set_title("Software OPC share by Shenzhen district")
    ax.set_xlabel("Month")
    ax.set_ylabel("sw_opc_new / sw_all_new")
    ax.legend(ncol=3, frameon=False)
    ax.grid(True, alpha=0.25)
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(OUT / "opc_share_timeseries_by_district.png", dpi=180)
    plt.close(fig)

    fig, axes = plt.subplots(3, 2, figsize=(11, 8), sharex=True, sharey=True)
    axes = axes.ravel()
    for ax, district in zip(axes, FOCUS_DISTRICTS, strict=True):
        sub = d[d["district"] == district].sort_values("date")
        ax.plot(sub["date"], sub["opc_share"], marker="o", linewidth=1.6, color="#1f77b4")
        ax.axvline(pd.Timestamp("2024-07-01"), color="black", linestyle="--", linewidth=1)
        timing = FOCUS_TIMING[district]
        if timing.post_month:
            ax.axvline(pd.Timestamp(timing.post_month + "-01"), color="#cc6677", linestyle=":", linewidth=1)
        ax.set_title(DISTRICT_EN[district])
        ax.grid(True, alpha=0.22)
    fig.suptitle("Software OPC share small multiples; black line marks 2024-07 company-law month", y=0.995)
    fig.tight_layout()
    fig.savefig(OUT / "opc_share_timeseries_facets.png", dpi=180)
    plt.close(fig)


def write_monthly_common_shock_check(df: pd.DataFrame) -> pd.DataFrame:
    d = df[df["complete_counts"] & df["district"].isin(FOCUS_DISTRICTS)].copy()
    months = ["2024-04", "2024-05", "2024-06", "2024-07", "2024-08", "2024-09"]
    pivot = d[d["month_id"].isin(months)].pivot(index="district", columns="month_id", values="opc_share").reset_index()
    pivot["district_en"] = pivot["district"].map(DISTRICT_EN)
    if {"2024-06", "2024-07"}.issubset(pivot.columns):
        pivot["delta_2024_07_vs_06_pp"] = (pivot["2024-07"] - pivot["2024-06"]) * 100
    if {"2024-06", "2024-08"}.issubset(pivot.columns):
        pivot["delta_2024_08_vs_06_pp"] = (pivot["2024-08"] - pivot["2024-06"]) * 100
    pivot.to_csv(OUT / "company_law_2024_07_share_check.csv", index=False, encoding="utf-8-sig")
    return pivot


def fmt(x: object, digits: int = 3) -> str:
    if pd.isna(x):
        return ""
    return f"{float(x):.{digits}f}"


def table_md(df: pd.DataFrame, cols: list[str]) -> list[str]:
    if df.empty:
        return ["_empty_"]
    lines = ["| " + " | ".join(cols) + " |", "| " + " | ".join(["---"] * len(cols)) + " |"]
    for _, row in df.iterrows():
        vals = []
        for col in cols:
            val = row[col]
            if isinstance(val, float):
                vals.append(fmt(val))
            else:
                vals.append(str(val))
        lines.append("| " + " | ".join(vals) + " |")
    return lines


def write_report(
    treatment: pd.DataFrame,
    ddd: pd.DataFrame,
    share: pd.DataFrame,
    ddd_event: pd.DataFrame,
    share_event: pd.DataFrame,
    shock: pd.DataFrame,
) -> None:
    focus_treat = treatment[(treatment["city"] == "深圳") & treatment["district"].isin(FOCUS_DISTRICTS)].copy()
    focus_treat["post_start_month"] = focus_treat["post_start_month"].replace("", "NA")
    ddd_short = ddd[
        [
            "spec",
            "coef",
            "cluster_se",
            "cluster_p",
            "permutation_p",
            "approx_pct_effect",
            "n_obs",
            "n_clusters",
        ]
    ].copy()
    share_short = share[
        [
            "spec",
            "coef",
            "cluster_se",
            "cluster_p",
            "permutation_p",
            "share_pp_effect",
            "n_obs",
            "n_clusters",
        ]
    ].copy()

    pre = ddd_event[ddd_event["rel_month"].between(-6, -2)].copy()
    post = ddd_event[ddd_event["rel_month"].between(0, 6)].copy()
    share_pre = share_event[share_event["rel_month"].between(-6, -2)].copy()
    primary = ddd[ddd["spec"] == "primary_all6_staggered"].iloc[0]
    primary_share = share[share["spec"] == "primary_all6_staggered"].iloc[0]

    lines: list[str] = []
    lines.append("# T15 v2 staggered DDD and event-study diagnostics")
    lines.append("")
    lines.append(f"- Input: `{INPUT}`")
    lines.append(f"- Output directory: `{OUT}`")
    lines.append("- Industry long table: software = `sw_opc_new`; non-exposed placebo = wholesale `placebo_nonai_opc_new`.")
    lines.append("- DDD model: `asinh(opc) ~ treated_post × software + district_month FE + industry_month FE + district_industry FE`, clustered by district.")
    lines.append("- Because there is no wholesale all-firm denominator, the `opc_share` check is a software-only DID, not a valid DDD.")
    lines.append("")
    lines.append("## Treatment timing: filled Shenzhen districts")
    lines.append("")
    lines.extend(
        table_md(
            focus_treat[
                ["district", "assigned_status", "post_start_month", "evidence", "confidence"]
            ],
            ["district", "assigned_status", "post_start_month", "evidence", "confidence"],
        )
    )
    lines.append("")
    lines.append("## Main DDD coefficients")
    lines.append("")
    lines.extend(
        table_md(
            ddd_short,
            ["spec", "coef", "cluster_se", "cluster_p", "permutation_p", "approx_pct_effect", "n_obs", "n_clusters"],
        )
    )
    lines.append("")
    lines.append("## Software OPC share check")
    lines.append("")
    lines.extend(
        table_md(
            share_short,
            ["spec", "coef", "cluster_se", "cluster_p", "permutation_p", "share_pp_effect", "n_obs", "n_clusters"],
        )
    )
    lines.append("")
    lines.append("## Event-study pulse check")
    lines.append("")
    lines.append(
        f"- Primary DDD triple coef = {fmt(primary['coef'])}, cluster p = {fmt(primary['cluster_p'])}, "
        f"permutation p = {fmt(primary['permutation_p'])}, approx pct = {fmt(primary['approx_pct_effect'], 1)}%."
    )
    lines.append(
        f"- Primary share DID coef = {fmt(primary_share['coef'])}, cluster p = {fmt(primary_share['cluster_p'])}, "
        f"permutation p = {fmt(primary_share['permutation_p'])}, share effect = {fmt(primary_share['share_pp_effect'], 1)} pp."
    )
    lines.append(
        f"- DDD pre-trend window rel -6..-2: max |coef| = {fmt(pre['coef'].abs().max())}, "
        f"min cluster p = {fmt(pre['cluster_p'].min())}; post window rel 0..6: max |coef| = {fmt(post['coef'].abs().max())}."
    )
    lines.append(
        f"- Share pre-trend window rel -6..-2: max |coef| = {fmt(share_pre['coef'].abs().max())}, "
        f"min cluster p = {fmt(share_pre['cluster_p'].min())}."
    )
    lines.append("")
    lines.append("Interpretation without polish: if the coefficient is not stable across the no-Luohu/early-strict checks, or the permutation p is large, do not call it an AI policy effect. With six districts, the cluster p-values are only descriptive; the permutation p is the safer small-sample diagnostic.")
    lines.append("")
    lines.append("## 2024-07 common-shock check")
    lines.append("")
    lines.append("The table below shows local software OPC-share changes around the 2024-07 company-law month. A broad simultaneous jump means simple post dummies are contaminated; district-month FE in the DDD is doing necessary work.")
    lines.append("")
    shock_show = shock[["district_en", "2024-05", "2024-06", "2024-07", "2024-08", "delta_2024_07_vs_06_pp", "delta_2024_08_vs_06_pp"]].copy()
    lines.extend(table_md(shock_show, list(shock_show.columns)))
    lines.append("")
    lines.append("## Output files")
    lines.append("")
    for filename in [
        "treatment_timing_table.csv",
        "treatment_timing_filled_shenzhen.csv",
        "ddd_results.csv",
        "share_did_results.csv",
        "ddd_event_study_asinh_opc.csv",
        "share_event_study_opc_share.csv",
        "permutation_distributions.csv",
        "company_law_2024_07_share_check.csv",
        "filled_shenzhen_summary.csv",
        "data_quality_flags.csv",
        "ddd_event_study_asinh_opc.png",
        "share_event_study_opc_share.png",
        "opc_share_timeseries_by_district.png",
        "opc_share_timeseries_facets.png",
    ]:
        lines.append(f"- `{filename}`")
    lines.append("")
    (OUT / "ddd_event_report.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    df = read_panel()
    treatment = write_treatment_table(df)
    write_data_quality(df)
    ddd, share, _ = run_regressions(df)
    ddd_event, share_event = run_event_studies(df)
    plot_event(
        ddd_event,
        "coef",
        "DDD event study: software vs wholesale OPC counts",
        "asinh count gap, relative to rel=-1",
        "ddd_event_study_asinh_opc.png",
    )
    plot_event(
        share_event,
        "coef",
        "Software OPC-share event study",
        "OPC share gap, relative to rel=-1",
        "share_event_study_opc_share.png",
    )
    plot_opc_share(df)
    shock = write_monthly_common_shock_check(df)
    write_report(treatment, ddd, share, ddd_event, share_event, shock)
    print(f"Wrote DDD/event-study outputs to {OUT}")


if __name__ == "__main__":
    main()
