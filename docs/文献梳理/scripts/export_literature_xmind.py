from __future__ import annotations

import importlib.util
import json
import re
import uuid
import zipfile
from pathlib import Path


BASE = Path("/Users/mac/computerscience/23实证选题探索/T15/docs/文献梳理")
GENERATOR = BASE / "scripts" / "generate_literature_card_html.py"
OUT_DIR = BASE / "xmind"
CARD_DIR = BASE / "T15_lit_cards_20260703"
PDF_BASE = Path("/Users/mac/computerscience/23实证选题探索/T15/bib/当前主线_文献库_20260702")
OVERVIEW = OUT_DIR / "T15_文献梳理总览_五组53篇_20260704.xmind"
PAPER_DIR = OUT_DIR / "T15_单篇文献XMind_20260704"


def load_literature_module():
    spec = importlib.util.spec_from_file_location("t15_lit", GENERATOR)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {GENERATOR}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def stable_id(*parts: str) -> str:
    raw = "::".join(parts)
    return str(uuid.uuid5(uuid.NAMESPACE_URL, raw))


def topic(title: str, *, children: list[dict] | None = None, note: str | None = None, labels: list[str] | None = None) -> dict:
    node = {
        "id": stable_id(title, note or "", *(child.get("title", "") for child in (children or []))),
        "class": "topic",
        "title": title[:250],
    }
    if children:
        node["children"] = {"attached": children}
    if note:
        node["notes"] = {"plain": {"content": note}}
    if labels:
        node["labels"] = labels[:8]
    return node


def sheet(root_title: str, children: list[dict]) -> list[dict]:
    return [
        {
            "id": stable_id("sheet", root_title),
            "class": "sheet",
            "title": root_title,
            "rootTopic": topic(root_title, children=children),
        }
    ]


def write_xmind(path: Path, root_title: str, children: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    content = sheet(root_title, children)
    metadata = {"creator": {"name": "Codex T15 literature workflow"}, "dataStructureVersion": "2"}
    manifest = {"file-entries": {"content.json": {}, "metadata.json": {}}}
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("content.json", json.dumps(content, ensure_ascii=False, separators=(",", ":")))
        zf.writestr("metadata.json", json.dumps(metadata, ensure_ascii=False, separators=(",", ":")))
        zf.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, separators=(",", ":")))
        zf.writestr("resources/", "")


def clean_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def paper_note(paper: dict, group_label: str) -> str:
    pdf_path = PDF_BASE / paper["pdf"]
    card_path = CARD_DIR / f"{paper['id']}.html"
    return "\n".join(
        [
            f"分组：{group_label}",
            f"作者：{paper['authors']}",
            f"本地 PDF：{pdf_path}",
            f"HTML 卡片：{card_path}",
            "",
            f"研究问题：{clean_text(paper['question'])}",
            f"研究结论：{clean_text(paper['conclusion'])}",
            f"数据 / 方法 / 设计：{clean_text(paper['design'])}",
            f"阅读重点：{clean_text(paper['what_to_read'])}",
            f"注意事项：{clean_text(paper['caveat'])}",
        ]
    )


def paper_topic(paper: dict, group_label: str, compact: bool = False) -> dict:
    labels = [paper["group"], "T15", "PDF" if (PDF_BASE / paper["pdf"]).exists() else "PDF缺失"]
    if compact:
        return topic(f"{paper['title']}｜{paper['authors']}", note=paper_note(paper, group_label), labels=labels)
    return topic(
        paper["title"],
        note=paper_note(paper, group_label),
        labels=labels,
        children=[
            topic("研究问题", note=paper["question"]),
            topic("研究结论", note=paper["conclusion"]),
            topic("数据 / 方法 / 设计", note=paper["design"]),
            topic("阅读重点", note=paper["what_to_read"]),
            topic("注意事项", note=paper["caveat"]),
        ],
    )


def main() -> None:
    mod = load_literature_module()
    group_labels = dict(mod.GROUPS)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PAPER_DIR.mkdir(parents=True, exist_ok=True)

    overview_groups = []
    for group_id, label in mod.GROUPS:
        papers = [p for p in mod.PAPERS if p["group"] == group_id]
        overview_groups.append(
            topic(
                f"{label}（{len(papers)}篇）",
                children=[paper_topic(p, label, compact=True) for p in papers],
                note=f"本组共 {len(papers)} 篇。用于从总览图快速定位文献，再进入单篇 XMind 或 HTML 卡片细读。",
                labels=[group_id],
            )
        )

    write_xmind(
        OVERVIEW,
        "T15 文献梳理总览：AI政策 / 一人公司 / AI技术 / 进入规制 / 识别策略",
        overview_groups,
    )

    for paper in mod.PAPERS:
        group_label = group_labels[paper["group"]]
        out = PAPER_DIR / f"{paper['id']}.xmind"
        write_xmind(out, paper["title"], [paper_topic(paper, group_label)])

    index_rows = [
        "# T15 XMind 文献整理工作流",
        "",
        f"- 总览 XMind：`{OVERVIEW}`",
        f"- 单篇 XMind 文件夹：`{PAPER_DIR}`",
        f"- 来源 HTML：`{BASE / 'T15_OPC_AI场景政策_文献梳理_20260703.html'}`",
        f"- 来源脚本：`{GENERATOR}`",
        "",
        "## 使用方式",
        "",
        "1. 先打开总览 XMind，从五组文献里挑要读的论文。",
        "2. 点开对应单篇 XMind，看研究问题、结论、方法、阅读重点和注意事项。",
        "3. 单篇 XMind 的备注里保留本地 PDF 和 HTML 卡片绝对路径。",
        "4. 深读 PDF 后，把真正读出来的变量、识别、机制和可引用页码补回单篇 XMind 或 Obsidian。",
        "",
        "## 当前分组",
        "",
    ]
    for group_id, label in mod.GROUPS:
        count = sum(1 for p in mod.PAPERS if p["group"] == group_id)
        index_rows.append(f"- {label}：{count} 篇")
    (OUT_DIR / "README_XMind工作流_20260704.md").write_text("\n".join(index_rows) + "\n", encoding="utf-8")

    print(json.dumps({
        "overview": str(OVERVIEW),
        "paper_dir": str(PAPER_DIR),
        "papers": len(mod.PAPERS),
        "groups": len(mod.GROUPS),
        "readme": str(OUT_DIR / "README_XMind工作流_20260704.md"),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
