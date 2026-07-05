#!/usr/bin/env python3
"""
Scopus keyword statistics and co-occurrence analysis.

The script intentionally avoids pandas/matplotlib so it can run on the local
Python environment used for this project. It uses csv/collections for parsing
and networkx for community detection / graph export.
"""

from __future__ import annotations

import argparse
import csv
import html
import itertools
import json
import math
import re
import statistics
import textwrap
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Iterable

import networkx as nx


DEFAULT_INPUT = (
    "/Users/mac/computerscience/23实证选题探索/T15/bib/"
    "export_e98d0c62-d3ba-4d58-8745-d9940c4e4dca_2026-06-21T225808.975439675.csv"
)
DEFAULT_OUTPUT = "/Users/mac/computerscience/23实证选题探索/T15/results/scopus_keyword_cooccurrence_20260622"

MAX_INDEX_TERMS_PER_RECORD = 18
MAX_COMBINED_TERMS_PER_RECORD = 30
TOP_KEYWORDS_FOR_NETWORK = 180
MAX_NETWORK_EDGES = 900
TOP_KEYWORDS_FOR_SOURCE_MATRIX = 70
TOP_SOURCES_FOR_MATRIX = 35

TARGET_MANAGEMENT_FINANCE_SOURCES = {
    "finance research letters",
    "international review of economics and finance",
    "international review of financial analysis",
    "emerging markets finance and trade",
    "technological forecasting and social change",
    "technovation",
    "internet research",
    "asia pacific journal of management",
    "information and management",
    "decision support systems",
    "international business review",
    "industry and innovation",
    "government information quarterly",
    "information and organization",
    "international journal of electronic commerce",
}


ALIASES = {
    "ai": "artificial intelligence",
    "artificial intelligence ai": "artificial intelligence",
    "artificial-intelligence": "artificial intelligence",
    "generative ai": "generative artificial intelligence",
    "generative-ai": "generative artificial intelligence",
    "generative artificial intelligence ai": "generative artificial intelligence",
    "genai": "generative artificial intelligence",
    "chat gpt": "chatgpt",
    "chat-gpt": "chatgpt",
    "chatgpt-4": "chatgpt",
    "large language model": "large language models",
    "large-language model": "large language models",
    "large language model llm": "large language models",
    "large language models llms": "large language models",
    "llm": "large language models",
    "llms": "large language models",
    "machine-learning": "machine learning",
    "deep-learning": "deep learning",
    "natural language processing nlp": "natural language processing",
    "block-chain": "blockchain",
    "block chain": "blockchain",
    "e commerce": "e-commerce",
    "ecommerce": "e-commerce",
    "electronic commerce": "e-commerce",
    "small and medium enterprises": "small and medium-sized enterprises",
    "small and medium sized enterprises": "small and medium-sized enterprises",
    "smes": "small and medium-sized enterprises",
    "corporate social responsibility csr": "corporate social responsibility",
    "environmental social and governance": "esg",
    "environmental social governance": "esg",
    "environmental, social and governance": "esg",
    "covid pandemic": "covid-19",
    "covid 19": "covid-19",
    "coronavirus disease 2019": "covid-19",
    "supply-chain": "supply chain",
    "supply chains": "supply chain",
    "supply chain management scm": "supply chain management",
    "supply chain resiliences": "supply chain resilience",
    "green innovations": "green innovation",
    "financial constraints": "financing constraints",
    "metaverses": "metaverse",
    "differences-in-differences": "difference-in-differences",
    "differences in differences": "difference-in-differences",
    "difference in differences": "difference-in-differences",
    "dynamics capability": "dynamic capabilities",
    "decision supports": "decision support systems",
    "language model": "large language models",
    "artificial intelligence technologies": "artificial intelligence",
    "carbon emission": "carbon emissions",
}

GENERIC_TERMS = {
    "",
    "a",
    "an",
    "the",
    "article",
    "articles",
    "review",
    "reviews",
    "literature review",
    "systematic literature review",
    "systematic review",
    "bibliometric analysis",
    "bibliometrics",
    "meta analysis",
    "meta-analysis",
    "study",
    "studies",
    "research",
    "analysis",
    "analyses",
    "empirical analysis",
    "framework",
    "model",
    "models",
    "system",
    "systems",
    "method",
    "methods",
    "methodology",
    "approach",
    "approaches",
    "case study",
    "survey",
    "surveys",
    "questionnaire",
    "questionnaires",
    "interview",
    "interviews",
    "data",
    "datasets",
    "information",
    "information use",
    "technology",
    "technologies",
    "decision making",
    "decisions makings",
    "behavioral research",
    "organisational",
    "comparative study",
    "theoretical study",
    "human",
    "humans",
    "female",
    "male",
    "adult",
    "adolescent",
    "young adult",
    "middle aged",
    "child",
    "demographics",
    "follow up",
    "cohort analysis",
    "cross-sectional study",
    "cross-sectional studies",
    "surveys and questionnaires",
    "retrospective studies",
    "aged",
    "priority journal",
    "controlled study",
    "major clinical study",
    "clinical article",
    "clinical outcome",
    "clinical effectiveness",
    "health personnel",
    "health care personnel",
    "clinician",
    "therapy",
    "diagnosis",
    "unclassified drug",
    "procedures",
}


def ensure_dirs(out_dir: Path) -> dict[str, Path]:
    paths = {
        "root": out_dir,
        "tables": out_dir / "tables",
        "network": out_dir / "network",
        "charts": out_dir / "charts",
        "logs": out_dir / "logs",
    }
    for path in paths.values():
        path.mkdir(parents=True, exist_ok=True)
    return paths


def clean_text(value: str) -> str:
    value = unicodedata.normalize("NFKC", value or "")
    value = value.replace("\ufeff", " ")
    value = value.replace("\u2019", "'").replace("\u2018", "'")
    value = value.replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", value).strip()


def source_key(value: str) -> str:
    value = clean_text(value).lower()
    value = value.replace("&", " and ")
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def source_allowed(source: str, source_filter: str) -> bool:
    if source_filter == "all":
        return True
    if source_filter == "target_management_finance":
        return source_key(source) in TARGET_MANAGEMENT_FINANCE_SOURCES
    raise ValueError(f"Unsupported source filter: {source_filter}")


def normalize_keyword(raw: str) -> str:
    s = clean_text(raw).lower()
    s = s.replace("&", " and ")
    s = re.sub(r"[\[\]{}()]", " ", s)
    s = re.sub(r"[/_,:;|]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip(" .-")
    s = ALIASES.get(s, s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def keyword_is_usable(keyword: str) -> bool:
    if keyword in GENERIC_TERMS:
        return False
    if len(keyword) < 2:
        return False
    if keyword.isdigit():
        return False
    return True


def split_keywords(raw: str) -> list[str]:
    raw = clean_text(raw)
    if not raw:
        return []
    parts = re.split(r"\s*;\s*", raw)
    out = []
    seen = set()
    for part in parts:
        kw = normalize_keyword(part)
        if kw and kw not in seen:
            seen.add(kw)
            out.append(kw)
    return out


def parse_int(value: str) -> int | None:
    value = clean_text(value)
    if not value:
        return None
    try:
        return int(float(value))
    except ValueError:
        return None


def write_csv(path: Path, rows: Iterable[dict], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def counter_rows(counter: Counter, key_name: str, total_records: int, limit: int | None = None) -> list[dict]:
    items = counter.most_common(limit)
    return [
        {
            key_name: key,
            "count": count,
            "share_of_records": round(count / total_records, 6) if total_records else 0,
        }
        for key, count in items
    ]


def edge_rows(edge_counter: Counter, node_freq: Counter, limit: int | None = None) -> list[dict]:
    rows = []
    for (a, b), weight in edge_counter.most_common(limit):
        fa = node_freq.get(a, 0)
        fb = node_freq.get(b, 0)
        rows.append(
            {
                "keyword_1": a,
                "keyword_2": b,
                "cooccurrence_count": weight,
                "freq_1": fa,
                "freq_2": fb,
                "jaccard": round(weight / (fa + fb - weight), 6) if fa + fb - weight else 0,
                "cosine_association": round(weight / math.sqrt(fa * fb), 6) if fa and fb else 0,
            }
        )
    return rows


def build_graph(node_freq: Counter, edge_counter: Counter) -> nx.Graph:
    top_nodes = {kw for kw, _ in node_freq.most_common(TOP_KEYWORDS_FOR_NETWORK)}
    candidate_edges = [
        (a, b, w)
        for (a, b), w in edge_counter.items()
        if a in top_nodes and b in top_nodes
    ]
    candidate_edges.sort(key=lambda x: (-x[2], x[0], x[1]))
    selected_edges = candidate_edges[:MAX_NETWORK_EDGES]

    graph = nx.Graph()
    for kw in top_nodes:
        graph.add_node(kw, frequency=int(node_freq[kw]))
    for a, b, weight in selected_edges:
        graph.add_edge(a, b, weight=int(weight))
    isolated = [n for n, degree in graph.degree() if degree == 0]
    graph.remove_nodes_from(isolated)

    if graph.number_of_edges():
        communities = list(nx.algorithms.community.greedy_modularity_communities(graph, weight="weight"))
    else:
        communities = []
    for cid, community in enumerate(sorted(communities, key=len, reverse=True), start=1):
        for node in community:
            graph.nodes[node]["community"] = cid
    for node in graph.nodes:
        graph.nodes[node].setdefault("community", 0)
        graph.nodes[node]["weighted_degree"] = int(graph.degree(node, weight="weight"))
    return graph


def graph_node_rows(graph: nx.Graph) -> list[dict]:
    rows = []
    for node, attrs in sorted(
        graph.nodes(data=True),
        key=lambda item: (-item[1].get("frequency", 0), item[0]),
    ):
        rows.append(
            {
                "keyword": node,
                "frequency": attrs.get("frequency", 0),
                "weighted_degree": attrs.get("weighted_degree", 0),
                "degree": graph.degree(node),
                "community": attrs.get("community", 0),
            }
        )
    return rows


def graph_edge_rows(graph: nx.Graph) -> list[dict]:
    rows = []
    for a, b, attrs in sorted(
        graph.edges(data=True),
        key=lambda item: (-item[2].get("weight", 0), item[0], item[1]),
    ):
        rows.append(
            {
                "keyword_1": a,
                "keyword_2": b,
                "weight": attrs.get("weight", 0),
                "community_1": graph.nodes[a].get("community", 0),
                "community_2": graph.nodes[b].get("community", 0),
            }
        )
    return rows


def community_rows(graph: nx.Graph) -> list[dict]:
    by_community: dict[int, list[str]] = defaultdict(list)
    for node, attrs in graph.nodes(data=True):
        by_community[int(attrs.get("community", 0))].append(node)
    rows = []
    for cid, nodes in sorted(by_community.items(), key=lambda x: (-len(x[1]), x[0])):
        ranked = sorted(
            nodes,
            key=lambda n: (-graph.nodes[n].get("frequency", 0), -graph.nodes[n].get("weighted_degree", 0), n),
        )
        rows.append(
            {
                "community": cid,
                "keyword_count": len(nodes),
                "total_frequency": sum(graph.nodes[n].get("frequency", 0) for n in nodes),
                "top_keywords": "; ".join(ranked[:18]),
            }
        )
    return rows


def source_keyword_focus(
    top_sources: list[str],
    top_keywords: list[str],
    source_keyword_counts: dict[str, Counter],
    source_counts: Counter,
) -> list[dict]:
    rows = []
    top_keyword_set = set(top_keywords)
    for source in top_sources:
        counter = source_keyword_counts[source]
        local = [(kw, count) for kw, count in counter.items() if kw in top_keyword_set]
        local.sort(key=lambda x: (-x[1], x[0]))
        for rank, (kw, count) in enumerate(local[:15], start=1):
            rows.append(
                {
                    "source_title": source,
                    "source_records": source_counts[source],
                    "rank_in_source": rank,
                    "keyword": kw,
                    "keyword_count_in_source": count,
                    "share_within_source": round(count / source_counts[source], 6) if source_counts[source] else 0,
                }
            )
    return rows


def source_keyword_wide(
    top_sources: list[str],
    top_keywords: list[str],
    source_keyword_counts: dict[str, Counter],
    source_counts: Counter,
) -> tuple[list[dict], list[str]]:
    fields = ["source_title", "source_records"] + top_keywords
    rows = []
    for source in top_sources:
        row = {"source_title": source, "source_records": source_counts[source]}
        for kw in top_keywords:
            row[kw] = source_keyword_counts[source].get(kw, 0)
        rows.append(row)
    return rows, fields


def keyword_year_wide(
    years: list[int],
    top_keywords: list[str],
    year_keyword_counts: dict[int, Counter],
    year_counts: Counter,
) -> tuple[list[dict], list[str]]:
    fields = ["keyword"] + [str(y) for y in years] + ["total"]
    rows = []
    for kw in top_keywords:
        row = {"keyword": kw}
        total = 0
        for year in years:
            count = year_keyword_counts[year].get(kw, 0)
            row[str(year)] = count
            total += count
        row["total"] = total
        rows.append(row)
    return rows, fields


def svg_bar_chart(
    path: Path,
    title: str,
    rows: list[tuple[str, float]],
    width: int = 1100,
    row_height: int = 28,
    left_pad: int = 330,
    right_pad: int = 110,
    top_pad: int = 70,
) -> None:
    if not rows:
        return
    height = top_pad + row_height * len(rows) + 38
    max_value = max(v for _, v in rows) or 1
    chart_width = width - left_pad - right_pad
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="24" y="34" font-family="Arial, sans-serif" font-size="22" font-weight="700" fill="#222">{html.escape(title)}</text>',
    ]
    for i, (label, value) in enumerate(rows):
        y = top_pad + i * row_height
        bar_w = chart_width * (value / max_value)
        fill = "#2b6cb0" if i % 2 == 0 else "#319795"
        label_text = label if len(label) <= 54 else label[:51] + "..."
        parts.append(
            f'<text x="24" y="{y + 18}" font-family="Arial, sans-serif" font-size="14" fill="#222">'
            f"{html.escape(label_text)}</text>"
        )
        parts.append(
            f'<rect x="{left_pad}" y="{y + 4}" width="{bar_w:.1f}" height="18" rx="2" fill="{fill}" opacity="0.86"/>'
        )
        parts.append(
            f'<text x="{left_pad + bar_w + 8}" y="{y + 18}" font-family="Arial, sans-serif" font-size="13" fill="#333">'
            f"{value:g}</text>"
        )
    parts.append("</svg>")
    path.write_text("\n".join(parts), encoding="utf-8")


def svg_year_chart(path: Path, title: str, year_counts: Counter, width: int = 1050, height: int = 520) -> None:
    years = sorted(y for y in year_counts if isinstance(y, int))
    if not years:
        return
    values = [year_counts[y] for y in years]
    max_value = max(values) or 1
    left, right, top, bottom = 72, 42, 68, 60
    chart_w = width - left - right
    chart_h = height - top - bottom
    bar_gap = 8
    bar_w = max(10, (chart_w - bar_gap * (len(years) - 1)) / len(years))
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="24" y="35" font-family="Arial, sans-serif" font-size="22" font-weight="700" fill="#222">{html.escape(title)}</text>',
        f'<line x1="{left}" y1="{top + chart_h}" x2="{width - right}" y2="{top + chart_h}" stroke="#333" stroke-width="1"/>',
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top + chart_h}" stroke="#333" stroke-width="1"/>',
    ]
    for i, (year, value) in enumerate(zip(years, values)):
        x = left + i * (bar_w + bar_gap)
        bar_h = chart_h * value / max_value
        y = top + chart_h - bar_h
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{bar_h:.1f}" fill="#2f855a" opacity="0.82"/>')
        if len(years) <= 18 or i % 2 == 0:
            parts.append(
                f'<text x="{x + bar_w / 2:.1f}" y="{top + chart_h + 22}" text-anchor="middle" '
                f'font-family="Arial, sans-serif" font-size="12" fill="#333">{year}</text>'
            )
        parts.append(
            f'<text x="{x + bar_w / 2:.1f}" y="{y - 5:.1f}" text-anchor="middle" '
            f'font-family="Arial, sans-serif" font-size="11" fill="#333">{value}</text>'
        )
    parts.append("</svg>")
    path.write_text("\n".join(parts), encoding="utf-8")


def svg_network(path: Path, graph: nx.Graph, title: str, max_nodes: int = 90, max_edges: int = 260) -> None:
    if not graph.number_of_nodes():
        return
    ranked_nodes = sorted(
        graph.nodes,
        key=lambda n: (-graph.nodes[n].get("frequency", 0), -graph.nodes[n].get("weighted_degree", 0), n),
    )[:max_nodes]
    sub = graph.subgraph(ranked_nodes).copy()
    ranked_edges = sorted(sub.edges(data=True), key=lambda e: (-e[2].get("weight", 0), e[0], e[1]))[:max_edges]
    sub2 = nx.Graph()
    for n in ranked_nodes:
        if n in sub:
            sub2.add_node(n, **sub.nodes[n])
    for a, b, attrs in ranked_edges:
        sub2.add_edge(a, b, **attrs)
    isolated = [n for n, degree in sub2.degree() if degree == 0]
    sub2.remove_nodes_from(isolated)
    if not sub2.number_of_nodes():
        return

    pos = nx.spring_layout(sub2, seed=42, weight="weight", k=0.7, iterations=180)
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    width, height = 1250, 900
    pad_x, pad_y = 90, 90
    palette = [
        "#2b6cb0",
        "#2f855a",
        "#b7791f",
        "#6b46c1",
        "#c53030",
        "#00838f",
        "#9b2c2c",
        "#4a5568",
        "#805ad5",
        "#276749",
    ]

    def scale(point: tuple[float, float]) -> tuple[float, float]:
        x, y = point
        sx = pad_x + (x - min_x) / (max_x - min_x + 1e-9) * (width - 2 * pad_x)
        sy = pad_y + (y - min_y) / (max_y - min_y + 1e-9) * (height - 2 * pad_y)
        return sx, sy

    max_freq = max(sub2.nodes[n].get("frequency", 1) for n in sub2.nodes)
    max_weight = max((attrs.get("weight", 1) for _, _, attrs in sub2.edges(data=True)), default=1)
    label_nodes = set(
        sorted(
            sub2.nodes,
            key=lambda n: (-sub2.nodes[n].get("frequency", 0), -sub2.nodes[n].get("weighted_degree", 0), n),
        )[:45]
    )

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="24" y="38" font-family="Arial, sans-serif" font-size="24" font-weight="700" fill="#222">{html.escape(title)}</text>',
    ]
    for a, b, attrs in sub2.edges(data=True):
        x1, y1 = scale(pos[a])
        x2, y2 = scale(pos[b])
        weight = attrs.get("weight", 1)
        stroke_w = 0.7 + 4.8 * math.sqrt(weight / max_weight)
        parts.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="#94a3b8" stroke-width="{stroke_w:.2f}" opacity="0.30"/>'
        )
    for n in sub2.nodes:
        x, y = scale(pos[n])
        freq = sub2.nodes[n].get("frequency", 1)
        cid = int(sub2.nodes[n].get("community", 0))
        color = palette[(cid - 1) % len(palette)] if cid else "#718096"
        radius = 5.5 + 17 * math.sqrt(freq / max_freq)
        parts.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius:.1f}" fill="{color}" opacity="0.84">'
            f'<title>{html.escape(n)} | freq={freq} | community={cid}</title></circle>'
        )
    for n in label_nodes:
        if n not in sub2:
            continue
        x, y = scale(pos[n])
        label = n if len(n) <= 34 else n[:31] + "..."
        parts.append(
            f'<text x="{x + 9:.1f}" y="{y - 9:.1f}" font-family="Arial, sans-serif" '
            f'font-size="12" fill="#111">{html.escape(label)}</text>'
        )
    parts.append("</svg>")
    path.write_text("\n".join(parts), encoding="utf-8")


def top_markdown(rows: list[dict], columns: list[str], n: int = 10) -> str:
    selected = rows[:n]
    if not selected:
        return ""
    header = "| " + " | ".join(columns) + " |"
    sep = "| " + " | ".join(["---"] * len(columns)) + " |"
    lines = [header, sep]
    for row in selected:
        lines.append("| " + " | ".join(str(row.get(c, "")) for c in columns) + " |")
    return "\n".join(lines)


def community_interpretation(top_keywords: str) -> str:
    kw = top_keywords.lower()
    if any(x in kw for x in ["supply chain", "logistics", "inventory", "resilience"]):
        return "供应链、运营与韧性"
    if any(x in kw for x in ["innovation", "r&d", "patent", "entrepreneurship"]):
        return "创新、技术采纳与创业"
    if any(x in kw for x in ["esg", "sustainability", "green", "environmental", "carbon"]):
        return "ESG、绿色转型与可持续"
    if any(x in kw for x in ["artificial intelligence", "machine learning", "chatgpt", "large language"]):
        return "AI、算法与数字技术"
    if any(x in kw for x in ["finance", "stock", "risk", "bank", "credit", "financial"]):
        return "金融市场、风险与公司金融"
    if any(x in kw for x in ["platform", "e-commerce", "social media", "online"]):
        return "平台、电子商务与线上行为"
    if any(x in kw for x in ["covid", "health", "pandemic"]):
        return "疫情、健康冲击与宏观后果"
    return "混合主题，需结合题名/摘要再判读"


def generate_report(
    out_dir: Path,
    input_path: Path,
    source_filter: str,
    stats: dict,
    source_rows: list[dict],
    year_rows: list[dict],
    author_keyword_rows: list[dict],
    combined_keyword_rows: list[dict],
    combined_edge_rows: list[dict],
    communities: list[dict],
) -> None:
    interpreted_communities = []
    for row in communities:
        item = dict(row)
        item["interpretation"] = community_interpretation(row.get("top_keywords", ""))
        interpreted_communities.append(item)

    source_md_rows = [
        {"source": r["source_title"], "count": r["count"], "share": f"{100*r['share_of_records']:.1f}%"}
        for r in source_rows[:12]
    ]
    year_md_rows = [
        {"year": r["year"], "count": r["count"], "share": f"{100*r['share_of_records']:.1f}%"}
        for r in year_rows[-12:]
    ]
    author_kw_md_rows = [
        {"keyword": r["keyword"], "count": r["count"], "share": f"{100*r['share_of_records']:.1f}%"}
        for r in author_keyword_rows[:18]
    ]
    combined_kw_md_rows = [
        {"keyword": r["keyword"], "count": r["count"], "share": f"{100*r['share_of_records']:.1f}%"}
        for r in combined_keyword_rows[:18]
    ]
    edge_md_rows = [
        {
            "keyword_1": r["keyword_1"],
            "keyword_2": r["keyword_2"],
            "count": r["cooccurrence_count"],
            "cosine": r["cosine_association"],
        }
        for r in combined_edge_rows[:18]
    ]
    comm_md_rows = [
        {
            "community": r["community"],
            "n": r["keyword_count"],
            "interpretation": r["interpretation"],
            "top_keywords": r["top_keywords"],
        }
        for r in interpreted_communities[:12]
    ]

    key_takeaways = []
    if source_rows:
        key_takeaways.append(
            f"文献池不是一个窄主题池，而是由 {source_rows[0]['source_title']} 等期刊主导的宽口径 Scopus 导出；"
            "因此关键词网络更适合用来识别拥挤主题和候选方向，而不是直接定题。"
        )
    if author_keyword_rows:
        key_takeaways.append(
            f"作者关键词最高频是 `{author_keyword_rows[0]['keyword']}`，说明主题重心应先从作者自报关键词判断，"
            "再用 Index Keywords 辅助补全。"
        )
    if interpreted_communities:
        labels = "、".join(dict.fromkeys(r["interpretation"] for r in interpreted_communities[:5]))
        key_takeaways.append(f"共现网络前几组大社区主要落在：{labels}。")
    key_takeaways.append(
        "如果下一步要为 AJG3 管理学期刊筛方向，建议优先用 `community_summary.csv` 和 `source_keyword_focus.csv` "
        "找“硬 X + 成熟 Y”的交叉点，再回到题名/摘要做人工判读。"
    )

    filter_label = "全池" if source_filter == "all" else "管理/金融/IS/创新目标来源子样本"
    report = f"""# Scopus 关键词共现与统计报告

生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

输入文件：`{input_path}`

输出目录：`{out_dir}`

分析口径：{filter_label}

## 口径

- 语料：Scopus CSV 单份导出，过滤后共 {stats['total_records']:,} 条记录；原始 CSV 共 {stats['raw_records']:,} 条记录。
- 来源过滤：{filter_label}。
- 年份范围：{stats.get('min_year', '')} - {stats.get('max_year', '')}。
- 作者关键词覆盖：{stats['records_with_author_keywords']:,} 条，占 {stats['records_with_author_keywords']/stats['total_records']:.1%}。
- Index Keywords 覆盖：{stats['records_with_index_keywords']:,} 条，占 {stats['records_with_index_keywords']/stats['total_records']:.1%}。
- 共现网络：以作者关键词为主，补入每篇前 {MAX_INDEX_TERMS_PER_RECORD} 个 Index Keywords；每篇最多保留 {MAX_COMBINED_TERMS_PER_RECORD} 个合并关键词，去掉少量明显通用/方法/医学索引噪声词。
- 注意：本报告只做关键词层面的结构识别，没有替代题名/摘要人工判读，也不等于可投稿选题结论。

## 快速结论

{chr(10).join('- ' + x for x in key_takeaways)}

## 基础统计

- 记录数：{stats['total_records']:,}
- 来源期刊/会议数：{stats['unique_sources']:,}
- 文献类型数：{stats['unique_document_types']:,}
- 作者关键词唯一规范项：{stats['unique_author_keywords']:,}
- Index Keywords 唯一规范项：{stats['unique_index_keywords']:,}
- 合并关键词唯一规范项：{stats['unique_combined_keywords']:,}
- 每篇作者关键词均值/中位数：{stats['avg_author_keywords']:.2f} / {stats['median_author_keywords']:.2f}
- 每篇合并关键词均值/中位数：{stats['avg_combined_keywords']:.2f} / {stats['median_combined_keywords']:.2f}

## Top Sources

{top_markdown(source_md_rows, ['source', 'count', 'share'], 12)}

## 年份分布

{top_markdown(year_md_rows, ['year', 'count', 'share'], 12)}

## 高频作者关键词

{top_markdown(author_kw_md_rows, ['keyword', 'count', 'share'], 18)}

## 高频合并关键词

{top_markdown(combined_kw_md_rows, ['keyword', 'count', 'share'], 18)}

## 高频关键词共现对

{top_markdown(edge_md_rows, ['keyword_1', 'keyword_2', 'count', 'cosine'], 18)}

## 共现网络社区

{top_markdown(comm_md_rows, ['community', 'n', 'interpretation', 'top_keywords'], 12)}

## 文件说明

- `tables/source_title_counts.csv`：来源期刊/会议频数。
- `tables/year_counts.csv`：年份频数。
- `tables/document_type_counts.csv`：文献类型频数。
- `tables/keyword_counts_author.csv`：作者关键词频数。
- `tables/keyword_counts_index.csv`：Index Keywords 频数。
- `tables/keyword_counts_combined.csv`：合并关键词频数。
- `tables/source_keyword_focus.csv`：Top 来源内的高频关键词，适合筛“哪些期刊在做什么”。
- `tables/keyword_source_matrix_top.csv`：Top 来源 x Top 关键词矩阵。
- `tables/keyword_year_matrix_top.csv`：Top 关键词按年份分布。
- `network/combined_keyword_nodes.csv`：合并关键词网络节点。
- `network/combined_keyword_edges.csv`：合并关键词网络边。
- `network/combined_keyword_network.graphml`：可导入 Gephi / Cytoscape 的网络文件。
- `network/community_summary.csv`：网络社区摘要。
- `charts/*.svg`：可直接浏览的统计图和网络图。

## 下一步建议

1. 先看 `source_keyword_focus.csv`，按期刊把关键词分开；这比全池 Top 词更接近“AJG3/导师资源期刊分别在做什么”。
2. 再看 `community_summary.csv`，挑出有硬 X 潜力的社区；不要从 `digital transformation`、`artificial intelligence` 这类拥挤大词本身定题。
3. 对候选社区追加题名/摘要抽样，尤其查 X 是否是制度、平台规则、监管、真实采纳或行政事件，Y 是否是成熟管理学 outcome。
"""
    (out_dir / "report_scopus_keyword_cooccurrence_20260622.md").write_text(report, encoding="utf-8")


def analyze(input_path: Path, out_dir: Path, source_filter: str) -> None:
    paths = ensure_dirs(out_dir)
    source_counts = Counter()
    year_counts = Counter()
    document_type_counts = Counter()
    language_counts = Counter()
    publication_stage_counts = Counter()
    open_access_counts = Counter()

    author_keyword_freq = Counter()
    index_keyword_freq = Counter()
    combined_keyword_freq = Counter()
    author_edge_counter = Counter()
    combined_edge_counter = Counter()

    source_keyword_counts: dict[str, Counter] = defaultdict(Counter)
    year_keyword_counts: dict[int, Counter] = defaultdict(Counter)
    source_year_counts = Counter()

    total_records = 0
    raw_records = 0
    excluded_by_source = 0
    records_with_author_keywords = 0
    records_with_index_keywords = 0
    author_kw_lengths = []
    index_kw_lengths = []
    combined_kw_lengths = []
    years_seen = []

    with input_path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            raw_records += 1
            source = clean_text(row.get("Source title", "")) or "UNKNOWN"
            if not source_allowed(source, source_filter):
                excluded_by_source += 1
                continue
            total_records += 1
            source_counts[source] += 1
            doc_type = clean_text(row.get("Document Type", "")) or "UNKNOWN"
            document_type_counts[doc_type] += 1
            language_counts[clean_text(row.get("Language of Original Document", "")) or "UNKNOWN"] += 1
            publication_stage_counts[clean_text(row.get("Publication Stage", "")) or "UNKNOWN"] += 1
            open_access_counts[clean_text(row.get("Open Access", "")) or "UNKNOWN"] += 1

            year = parse_int(row.get("Year", ""))
            if year is not None:
                year_counts[year] += 1
                years_seen.append(year)
                source_year_counts[(source, year)] += 1

            author_terms_all = split_keywords(row.get("Author Keywords", ""))
            index_terms_all = split_keywords(row.get("Index Keywords", ""))
            author_terms = [kw for kw in author_terms_all if keyword_is_usable(kw)]
            index_terms = [kw for kw in index_terms_all if keyword_is_usable(kw)]

            if author_terms_all:
                records_with_author_keywords += 1
            if index_terms_all:
                records_with_index_keywords += 1

            author_set = list(dict.fromkeys(author_terms))
            index_limited = []
            seen_index = set(author_set)
            for kw in index_terms:
                if kw not in seen_index:
                    seen_index.add(kw)
                    index_limited.append(kw)
                if len(index_limited) >= MAX_INDEX_TERMS_PER_RECORD:
                    break
            combined = list(dict.fromkeys(author_set + index_limited))[:MAX_COMBINED_TERMS_PER_RECORD]

            author_kw_lengths.append(len(author_set))
            index_kw_lengths.append(len(index_terms))
            combined_kw_lengths.append(len(combined))

            for kw in author_set:
                author_keyword_freq[kw] += 1
            for kw in set(index_terms):
                index_keyword_freq[kw] += 1
            for kw in combined:
                combined_keyword_freq[kw] += 1
                source_keyword_counts[source][kw] += 1
                if year is not None:
                    year_keyword_counts[year][kw] += 1

            for a, b in itertools.combinations(sorted(author_set), 2):
                author_edge_counter[(a, b)] += 1
            for a, b in itertools.combinations(sorted(combined), 2):
                combined_edge_counter[(a, b)] += 1

    source_rows = counter_rows(source_counts, "source_title", total_records)
    year_rows = counter_rows(Counter(dict(sorted(year_counts.items()))), "year", total_records)
    document_type_rows = counter_rows(document_type_counts, "document_type", total_records)
    language_rows = counter_rows(language_counts, "language", total_records)
    stage_rows = counter_rows(publication_stage_counts, "publication_stage", total_records)
    open_access_rows = counter_rows(open_access_counts, "open_access", total_records)

    author_keyword_rows = counter_rows(author_keyword_freq, "keyword", total_records)
    index_keyword_rows = counter_rows(index_keyword_freq, "keyword", total_records)
    combined_keyword_rows = counter_rows(combined_keyword_freq, "keyword", total_records)
    author_edges = edge_rows(author_edge_counter, author_keyword_freq, 5000)
    combined_edges = edge_rows(combined_edge_counter, combined_keyword_freq, 10000)

    combined_graph = build_graph(combined_keyword_freq, combined_edge_counter)
    author_graph = build_graph(author_keyword_freq, author_edge_counter)

    combined_nodes = graph_node_rows(combined_graph)
    combined_graph_edges = graph_edge_rows(combined_graph)
    author_nodes = graph_node_rows(author_graph)
    author_graph_edges = graph_edge_rows(author_graph)
    community_summary = community_rows(combined_graph)

    top_sources = [source for source, _ in source_counts.most_common(TOP_SOURCES_FOR_MATRIX)]
    top_keywords = [kw for kw, _ in combined_keyword_freq.most_common(TOP_KEYWORDS_FOR_SOURCE_MATRIX)]
    focus_rows = source_keyword_focus(top_sources, top_keywords, source_keyword_counts, source_counts)
    source_kw_wide_rows, source_kw_fields = source_keyword_wide(top_sources, top_keywords, source_keyword_counts, source_counts)
    years = sorted(year_counts)
    keyword_year_rows, keyword_year_fields = keyword_year_wide(years, top_keywords, year_keyword_counts, year_counts)

    source_year_rows = [
        {"source_title": source, "year": year, "count": count}
        for (source, year), count in sorted(source_year_counts.items(), key=lambda x: (x[0][0], x[0][1]))
    ]

    write_csv(paths["tables"] / "source_title_counts.csv", source_rows, ["source_title", "count", "share_of_records"])
    write_csv(paths["tables"] / "year_counts.csv", year_rows, ["year", "count", "share_of_records"])
    write_csv(paths["tables"] / "source_year_counts.csv", source_year_rows, ["source_title", "year", "count"])
    write_csv(paths["tables"] / "document_type_counts.csv", document_type_rows, ["document_type", "count", "share_of_records"])
    write_csv(paths["tables"] / "language_counts.csv", language_rows, ["language", "count", "share_of_records"])
    write_csv(paths["tables"] / "publication_stage_counts.csv", stage_rows, ["publication_stage", "count", "share_of_records"])
    write_csv(paths["tables"] / "open_access_counts.csv", open_access_rows, ["open_access", "count", "share_of_records"])
    write_csv(paths["tables"] / "keyword_counts_author.csv", author_keyword_rows, ["keyword", "count", "share_of_records"])
    write_csv(paths["tables"] / "keyword_counts_index.csv", index_keyword_rows, ["keyword", "count", "share_of_records"])
    write_csv(paths["tables"] / "keyword_counts_combined.csv", combined_keyword_rows, ["keyword", "count", "share_of_records"])
    write_csv(paths["tables"] / "author_keyword_pairs_top.csv", author_edges, ["keyword_1", "keyword_2", "cooccurrence_count", "freq_1", "freq_2", "jaccard", "cosine_association"])
    write_csv(paths["tables"] / "combined_keyword_pairs_top.csv", combined_edges, ["keyword_1", "keyword_2", "cooccurrence_count", "freq_1", "freq_2", "jaccard", "cosine_association"])
    write_csv(paths["tables"] / "source_keyword_focus.csv", focus_rows, ["source_title", "source_records", "rank_in_source", "keyword", "keyword_count_in_source", "share_within_source"])
    write_csv(paths["tables"] / "keyword_source_matrix_top.csv", source_kw_wide_rows, source_kw_fields)
    write_csv(paths["tables"] / "keyword_year_matrix_top.csv", keyword_year_rows, keyword_year_fields)

    write_csv(paths["network"] / "combined_keyword_nodes.csv", combined_nodes, ["keyword", "frequency", "weighted_degree", "degree", "community"])
    write_csv(paths["network"] / "combined_keyword_edges.csv", combined_graph_edges, ["keyword_1", "keyword_2", "weight", "community_1", "community_2"])
    write_csv(paths["network"] / "author_keyword_nodes.csv", author_nodes, ["keyword", "frequency", "weighted_degree", "degree", "community"])
    write_csv(paths["network"] / "author_keyword_edges.csv", author_graph_edges, ["keyword_1", "keyword_2", "weight", "community_1", "community_2"])
    write_csv(paths["network"] / "community_summary.csv", community_summary, ["community", "keyword_count", "total_frequency", "top_keywords"])
    nx.write_graphml(combined_graph, paths["network"] / "combined_keyword_network.graphml")
    nx.write_graphml(author_graph, paths["network"] / "author_keyword_network.graphml")

    svg_bar_chart(
        paths["charts"] / "top_sources.svg",
        "Top Sources in Scopus Export",
        [(r["source_title"], r["count"]) for r in source_rows[:24]],
    )
    svg_year_chart(paths["charts"] / "year_trend.svg", "Records by Year", year_counts)
    svg_bar_chart(
        paths["charts"] / "top_author_keywords.svg",
        "Top Author Keywords",
        [(r["keyword"], r["count"]) for r in author_keyword_rows[:28]],
    )
    svg_bar_chart(
        paths["charts"] / "top_combined_keywords.svg",
        "Top Combined Keywords",
        [(r["keyword"], r["count"]) for r in combined_keyword_rows[:28]],
    )
    svg_bar_chart(
        paths["charts"] / "top_combined_keyword_pairs.svg",
        "Top Combined Keyword Co-occurrence Pairs",
        [(f"{r['keyword_1']} + {r['keyword_2']}", r["cooccurrence_count"]) for r in combined_edges[:26]],
        left_pad=500,
        width=1300,
    )
    svg_bar_chart(
        paths["charts"] / "community_sizes.svg",
        "Keyword Network Community Sizes",
        [(f"C{r['community']}: {r['top_keywords'][:70]}", r["keyword_count"]) for r in community_summary[:18]],
        left_pad=560,
        width=1350,
    )
    svg_network(paths["charts"] / "combined_keyword_network_top.svg", combined_graph, "Combined Keyword Co-occurrence Network")

    stats = {
        "input_path": str(input_path),
        "output_dir": str(out_dir),
        "source_filter": source_filter,
        "raw_records": raw_records,
        "excluded_by_source": excluded_by_source,
        "total_records": total_records,
        "records_with_author_keywords": records_with_author_keywords,
        "records_with_index_keywords": records_with_index_keywords,
        "unique_sources": len(source_counts),
        "unique_document_types": len(document_type_counts),
        "unique_author_keywords": len(author_keyword_freq),
        "unique_index_keywords": len(index_keyword_freq),
        "unique_combined_keywords": len(combined_keyword_freq),
        "min_year": min(years_seen) if years_seen else None,
        "max_year": max(years_seen) if years_seen else None,
        "avg_author_keywords": statistics.mean(author_kw_lengths) if author_kw_lengths else 0,
        "median_author_keywords": statistics.median(author_kw_lengths) if author_kw_lengths else 0,
        "avg_index_keywords": statistics.mean(index_kw_lengths) if index_kw_lengths else 0,
        "median_index_keywords": statistics.median(index_kw_lengths) if index_kw_lengths else 0,
        "avg_combined_keywords": statistics.mean(combined_kw_lengths) if combined_kw_lengths else 0,
        "median_combined_keywords": statistics.median(combined_kw_lengths) if combined_kw_lengths else 0,
        "combined_graph_nodes": combined_graph.number_of_nodes(),
        "combined_graph_edges": combined_graph.number_of_edges(),
        "author_graph_nodes": author_graph.number_of_nodes(),
        "author_graph_edges": author_graph.number_of_edges(),
        "top_sources": source_rows[:20],
        "top_author_keywords": author_keyword_rows[:40],
        "top_combined_keywords": combined_keyword_rows[:40],
        "top_combined_edges": combined_edges[:40],
    }
    (paths["logs"] / "run_summary.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")

    generate_report(
        out_dir=out_dir,
        input_path=input_path,
        source_filter=source_filter,
        stats=stats,
        source_rows=source_rows,
        year_rows=year_rows,
        author_keyword_rows=author_keyword_rows,
        combined_keyword_rows=combined_keyword_rows,
        combined_edge_rows=combined_edges,
        communities=community_summary,
    )

    print(json.dumps({k: stats[k] for k in [
        "source_filter",
        "raw_records",
        "excluded_by_source",
        "total_records",
        "min_year",
        "max_year",
        "unique_sources",
        "unique_author_keywords",
        "unique_combined_keywords",
        "combined_graph_nodes",
        "combined_graph_edges",
    ]}, ensure_ascii=False, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyze Scopus keyword statistics and co-occurrence network.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent(
            f"""
            Defaults:
              input:  {DEFAULT_INPUT}
              output: {DEFAULT_OUTPUT}
            """
        ),
    )
    parser.add_argument("--input", default=DEFAULT_INPUT)
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--source-filter",
        default="all",
        choices=["all", "target_management_finance"],
        help="Use all sources or a target management/finance/IS/innovation journal subset.",
    )
    args = parser.parse_args()
    analyze(Path(args.input), Path(args.output), args.source_filter)


if __name__ == "__main__":
    main()
