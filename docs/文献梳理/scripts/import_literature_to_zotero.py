from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape


BASE = Path("/Users/mac/computerscience/23实证选题探索/T15/docs/文献梳理")
SOURCE_SCRIPT = BASE / "scripts/generate_literature_card_html.py"
BIB_BASE = Path("/Users/mac/computerscience/23实证选题探索/T15/bib/当前主线_文献库_20260702")
RDF_OUT = BASE / "T15_literature_zotero_import_20260703.rdf"
MAP_OUT = BASE / "zotero_link_map_20260703.json"
API_BASE = "http://127.0.0.1:23119"
LOCAL_USER = "/api/users/0"
ROOT_COLLECTION_NAME = "T15 文献梳理 20260703"
EXPECTED_PARENT_NAME = "一人公司论文"

GROUP_COLLECTIONS = {
    "ai_policy": "01 AI政策对创业与企业进入",
    "one_person": "02 一人公司与法律组织形式",
    "ai_tech": "03 AI技术与创业进入",
    "entry_background": "04 进入规制与注册改革背景",
}


def load_papers() -> tuple[list[tuple[str, str]], list[dict[str, str]]]:
    spec = importlib.util.spec_from_file_location("t15_lit", SOURCE_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {SOURCE_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.GROUPS, module.PAPERS


def request(
    path: str,
    *,
    method: str = "GET",
    data: bytes | str | dict[str, Any] | list[Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 60.0,
) -> tuple[int, dict[str, str], bytes]:
    req_headers = dict(headers or {})
    body: bytes | None = None
    if isinstance(data, (dict, list)):
        body = json.dumps(data).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/json")
    elif isinstance(data, str):
        body = data.encode("utf-8")
    elif isinstance(data, bytes):
        body = data

    if path.startswith("/api"):
        req_headers.setdefault("Zotero-API-Version", "3")
    if path.startswith("/connector"):
        req_headers.setdefault("X-Zotero-Connector-API-Version", "3")

    req = urllib.request.Request(API_BASE + path, data=body, method=method, headers=req_headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return response.status, dict(response.headers.items()), response.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"{method} {path} failed: status={exc.code} detail={detail}") from exc


def api_json(path: str) -> Any:
    _, _, body = request(path)
    return json.loads(body.decode("utf-8") or "null")


def connector_json(path: str, payload: Any) -> Any:
    _, _, body = request(path, method="POST", data=payload)
    text = body.decode("utf-8", errors="replace")
    return json.loads(text or "null")


def paged(path: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    start = 0
    while True:
        sep = "&" if "?" in path else "?"
        page_path = f"{path}{sep}limit=100&start={start}"
        status, headers, body = request(page_path)
        if status != 200:
            raise RuntimeError(f"GET {page_path} returned {status}")
        chunk = json.loads(body.decode("utf-8") or "[]")
        rows.extend(chunk)
        total = headers.get("Total-Results")
        if total is not None and start + 100 >= int(total):
            break
        if total is None and len(chunk) < 100:
            break
        start += 100
    return rows


def collection_rows() -> list[dict[str, Any]]:
    return paged(f"{LOCAL_USER}/collections?include=data")


def selected_target() -> dict[str, Any]:
    return connector_json("/connector/getSelectedCollection", {})


def selected_collection_key(target: dict[str, Any], collections: list[dict[str, Any]]) -> str | None:
    name = target.get("name")
    if not name:
        return None
    matches = [c for c in collections if c.get("data", {}).get("name") == name]
    if len(matches) == 1:
        return matches[0]["data"]["key"]
    return None


def find_collection(
    collections: list[dict[str, Any]],
    *,
    name: str,
    parent_key: str | bool | None = None,
) -> dict[str, Any] | None:
    for row in collections:
        data = row.get("data", {})
        if data.get("name") != name:
            continue
        if parent_key is not None and data.get("parentCollection") != parent_key:
            continue
        return row
    return None


def creator_names(raw: str) -> list[str]:
    text = re.sub(r"[，,]\s*\d{4}.*$", "", raw).strip()
    text = re.sub(r"\b\d{4}.*$", "", text).strip(" ，,")
    text = text.replace(" / ", "、")
    text = re.sub(r"\s+&\s+|\s+and\s+", "、", text, flags=re.I)
    parts = re.split(r"、|,\s*", text)
    cleaned = []
    for part in parts:
        part = part.strip()
        if not part or part in {"working paper", "版本待核", "工作稿副本"}:
            continue
        cleaned.append(part)
    return cleaned[:8]


def year(raw: str) -> str:
    match = re.search(r"(19|20)\d{2}", raw)
    return match.group(0) if match else ""


def file_uri(path: Path) -> str:
    return path.resolve().as_uri()


def x(value: str) -> str:
    return escape(value, {'"': "&quot;"})


def rdf_for(papers: list[dict[str, str]]) -> str:
    lines = [
        '<?xml version="1.0" encoding="utf-8"?>',
        '<rdf:RDF',
        '  xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"',
        '  xmlns:dc="http://purl.org/dc/elements/1.1/"',
        '  xmlns:dcterms="http://purl.org/dc/terms/"',
        '  xmlns:link="http://purl.org/rss/1.0/modules/link/"',
        '  xmlns:z="http://www.zotero.org/namespaces/export#"',
        '>',
        f'  <z:Collection rdf:about="urn:t15:collection:root">',
        f"    <dc:title>{x(ROOT_COLLECTION_NAME)}</dc:title>",
    ]
    for group_id in GROUP_COLLECTIONS:
        lines.append(f'    <dcterms:hasPart rdf:resource="urn:t15:collection:{group_id}"/>')
    lines.append("  </z:Collection>")

    for group_id, name in GROUP_COLLECTIONS.items():
        lines.extend(
            [
                f'  <z:Collection rdf:about="urn:t15:collection:{group_id}">',
                f"    <dc:title>{x(name)}</dc:title>",
            ]
        )
        for paper in papers:
            if paper["group"] == group_id:
                lines.append(f'    <dcterms:hasPart rdf:resource="urn:t15:paper:{paper["id"]}"/>')
        lines.append("  </z:Collection>")

    lines.extend(rdf_item_blocks(papers))

    lines.append("</rdf:RDF>")
    return "\n".join(lines) + "\n"


def rdf_item_blocks(papers: list[dict[str, str]]) -> list[str]:
    lines: list[str] = []
    for paper in papers:
        pdf_path = BIB_BASE / paper["pdf"]
        if not pdf_path.exists():
            raise FileNotFoundError(pdf_path)
        item_uri = f"urn:t15:paper:{paper['id']}"
        attachment_uri = f"urn:t15:attachment:{paper['id']}"
        lines.extend(
            [
                f'  <rdf:Description rdf:about="{item_uri}">',
                "    <z:itemType>journalArticle</z:itemType>",
                f"    <dc:title>{x(paper['title'])}</dc:title>",
            ]
        )
        for creator in creator_names(paper["authors"]):
            lines.append(f"    <dc:creator>{x(creator)}</dc:creator>")
        y = year(paper["authors"])
        if y:
            lines.append(f"    <dc:date>{x(y)}</dc:date>")
        lines.extend(
            [
                "    <dc:subject>T15文献梳理</dc:subject>",
                f"    <dc:subject>{x(GROUP_COLLECTIONS[paper['group']])}</dc:subject>",
                f"    <z:abstractNote>{x(paper['question'] + ' ' + paper['conclusion'])}</z:abstractNote>",
                f"    <z:extra>{x('Local PDF: ' + str(pdf_path))}</z:extra>",
                f'    <link:link rdf:resource="{attachment_uri}"/>',
                "  </rdf:Description>",
                f'  <rdf:Description rdf:about="{attachment_uri}">',
                '    <rdf:type rdf:resource="http://www.zotero.org/namespaces/export#Attachment"/>',
                f"    <dc:title>{x('Full Text PDF - ' + paper['title'])}</dc:title>",
                "    <link:type>application/pdf</link:type>",
                f'    <z:path rdf:resource="{x(file_uri(pdf_path))}"/>',
                "  </rdf:Description>",
            ]
        )
    return lines


def rdf_for_items_only(papers: list[dict[str, str]]) -> str:
    lines = [
        '<?xml version="1.0" encoding="utf-8"?>',
        '<rdf:RDF',
        '  xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"',
        '  xmlns:dc="http://purl.org/dc/elements/1.1/"',
        '  xmlns:link="http://purl.org/rss/1.0/modules/link/"',
        '  xmlns:z="http://www.zotero.org/namespaces/export#"',
        '>',
    ]
    lines.extend(rdf_item_blocks(papers))
    lines.append("</rdf:RDF>")
    return "\n".join(lines) + "\n"


def import_rdf(path: Path, *, session: str | None = None) -> tuple[str, list[dict[str, Any]]]:
    session = session or f"codex-t15-lit-{uuid.uuid4().hex}"
    status, _, body = request(
        f"/connector/import?session={urllib.parse.quote(session)}",
        method="POST",
        data=path.read_bytes(),
        headers={"Content-Type": "application/rdf+xml"},
        timeout=180.0,
    )
    if status != 201:
        raise RuntimeError(f"Zotero import returned {status}")
    text = body.decode("utf-8", errors="replace")
    return session, json.loads(text or "[]")


def update_session(session: str, target_id: str, tags: list[str] | None = None) -> None:
    connector_json(
        "/connector/updateSession",
        {
            "sessionID": session,
            "target": target_id,
            "tags": tags or [],
        },
    )


def target_ids_by_name() -> dict[str, str]:
    target = selected_target()
    out: dict[str, str] = {}
    for row in target.get("targets", []):
        name = row.get("name")
        target_id = row.get("id")
        if name and target_id:
            out[name] = target_id
    return out


def collection_item_count(collection_key: str) -> int:
    _, headers, body = request(f"{LOCAL_USER}/collections/{collection_key}/items/top?include=data&limit=1")
    total = headers.get("Total-Results")
    if total is not None:
        return int(total)
    return len(json.loads(body.decode("utf-8") or "[]"))


def ensure_group_items(
    papers: list[dict[str, str]],
    root_key: str,
    *,
    import_dir: Path,
) -> dict[str, int]:
    collections = collection_rows()
    targets = target_ids_by_name()
    imported_by_group: dict[str, int] = {}
    for group_id, group_name in GROUP_COLLECTIONS.items():
        collection = find_collection(collections, name=group_name, parent_key=root_key)
        if collection is None:
            raise RuntimeError(f"Missing Zotero collection: {group_name}")
        collection_key = collection["data"]["key"]
        if collection_item_count(collection_key) > 0:
            imported_by_group[group_id] = 0
            continue
        target_id = targets.get(group_name)
        if not target_id:
            raise RuntimeError(f"Cannot find connector target id for {group_name}")
        group_papers = [paper for paper in papers if paper["group"] == group_id]
        group_path = import_dir / f"T15_literature_zotero_import_20260703_{group_id}.rdf"
        group_path.write_text(rdf_for_items_only(group_papers), encoding="utf-8")
        session, imported = import_rdf(group_path)
        update_session(session, target_id, tags=["T15文献梳理", group_name])
        imported_by_group[group_id] = len(imported)
        time.sleep(1.0)
    return imported_by_group


def item_title(item: dict[str, Any]) -> str:
    return item.get("data", {}).get("title") or item.get("title") or ""


def scan_mapping(papers: list[dict[str, str]], root_key: str) -> dict[str, dict[str, str]]:
    collections = collection_rows()
    group_keys = {
        group_id: find_collection(collections, name=name, parent_key=root_key)
        for group_id, name in GROUP_COLLECTIONS.items()
    }
    missing_groups = [GROUP_COLLECTIONS[g] for g, row in group_keys.items() if row is None]
    if missing_groups:
        raise RuntimeError(f"Missing imported Zotero subcollections: {missing_groups}")

    mapping: dict[str, dict[str, str]] = {}
    for group_id, row in group_keys.items():
        collection_key = row["data"]["key"]
        items = paged(f"{LOCAL_USER}/collections/{collection_key}/items/top?include=data")
        by_title = {item_title(item): item for item in items}
        for paper in [p for p in papers if p["group"] == group_id]:
            item = by_title.get(paper["title"])
            if not item:
                continue
            item_key = item["data"]["key"]
            children = api_json(f"{LOCAL_USER}/items/{item_key}/children?include=data")
            attachment_key = ""
            for child in children:
                data = child.get("data", {})
                if data.get("itemType") == "attachment" and (
                    data.get("contentType") == "application/pdf"
                    or str(data.get("title", "")).lower().endswith(".pdf")
                    or "PDF" in str(data.get("title", ""))
                ):
                    attachment_key = data["key"]
                    break
            if not attachment_key:
                continue
            mapping[paper["id"]] = {
                "title": paper["title"],
                "collection": GROUP_COLLECTIONS[group_id],
                "zotero_item_key": item_key,
                "attachment_key": attachment_key,
                "zotero_select": f"zotero://select/library/items/{item_key}",
                "zotero_open_pdf": f"zotero://open-pdf/library/items/{attachment_key}",
            }
    return mapping


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force-duplicate-import", action="store_true")
    parser.add_argument("--skip-expected-parent-check", action="store_true")
    args = parser.parse_args()

    _, papers = load_papers()
    target = selected_target()
    collections = collection_rows()
    parent_name = target.get("name")
    if not args.skip_expected_parent_check and parent_name != EXPECTED_PARENT_NAME:
        raise SystemExit(
            f"当前 Zotero 选中集合是 {parent_name!r}，不是 {EXPECTED_PARENT_NAME!r}。"
            "请先在 Zotero 选中目标集合，或加 --skip-expected-parent-check。"
        )

    parent_key = selected_collection_key(target, collections)
    existing_root = find_collection(collections, name=ROOT_COLLECTION_NAME, parent_key=parent_key)

    RDF_OUT.write_text(rdf_for(papers), encoding="utf-8")

    imported_count = 0
    if existing_root is None or args.force_duplicate_import:
        _, imported_items = import_rdf(RDF_OUT)
        imported_count = len(imported_items)
        time.sleep(2.0)
        collections = collection_rows()
        existing_root = find_collection(collections, name=ROOT_COLLECTION_NAME, parent_key=parent_key)
        if existing_root is None:
            existing_root = find_collection(collections, name=ROOT_COLLECTION_NAME)
    if existing_root is None:
        raise RuntimeError(f"Cannot find imported root collection: {ROOT_COLLECTION_NAME}")

    root_key = existing_root["data"]["key"]
    imported_by_group = ensure_group_items(papers, root_key, import_dir=BASE)
    mapping = scan_mapping(papers, root_key)
    MAP_OUT.write_text(json.dumps(mapping, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        json.dumps(
            {
                "selected_parent": parent_name,
                "root_collection": ROOT_COLLECTION_NAME,
                "root_collection_key": root_key,
                "rdf_path": str(RDF_OUT),
                "papers": len(papers),
                "imported_top_items_this_run": imported_count,
                "group_imported_top_items_this_run": imported_by_group,
                "mapped_pdf_links": len(mapping),
                "map_path": str(MAP_OUT),
                "missing_mapping": [p["id"] for p in papers if p["id"] not in mapping],
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
