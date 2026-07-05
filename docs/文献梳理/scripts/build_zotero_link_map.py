from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

import generate_literature_card_html as cards


OUT = Path("/Users/mac/computerscience/23实证选题探索/T15/docs/文献梳理/zotero_link_map_20260703.json")
BASE_URL = "http://127.0.0.1:23119"
HEADERS = {"Zotero-API-Version": "3"}


def request(path: str):
    req = urllib.request.Request(BASE_URL + path, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=5) as res:
        return json.loads(res.read().decode("utf-8"))


def normalize(text: str) -> set[str]:
    text = text.lower()
    text = re.sub(r"[\u2018\u2019\u201c\u201d\"'`]", " ", text)
    text = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", text)
    return {t for t in text.split() if len(t) > 1}


def score(query_title: str, zotero_title: str | None) -> float:
    if not zotero_title:
        return 0.0
    q = normalize(query_title)
    z = normalize(zotero_title)
    if not q or not z:
        return 0.0
    return len(q & z) / max(1, len(q | z))


def search_items(query_text: str):
    params = urllib.parse.urlencode({"q": query_text, "limit": 10})
    return request(f"/api/users/0/items/top?{params}")


def children(item_key: str):
    return request(f"/api/users/0/items/{urllib.parse.quote(item_key)}/children")


def summarize_item(item: dict) -> dict:
    data = item.get("data", item)
    return {
        "key": item.get("key") or data.get("key"),
        "title": data.get("title"),
        "itemType": data.get("itemType"),
    }


def find_attachment(paper: dict) -> dict | None:
    query_candidates = [
        paper["title"],
        paper["title"].split(":")[0],
        paper["authors"].split("，")[0],
    ]
    best = None
    best_score = 0.0
    for query in query_candidates:
        query = query.strip()
        if not query:
            continue
        try:
            items = search_items(query)
        except Exception:
            continue
        for item in items:
            item_summary = summarize_item(item)
            s = score(paper["title"], item_summary.get("title"))
            if s > best_score:
                best = item_summary
                best_score = s
    if not best or best_score < 0.18:
        return None

    try:
        kids = children(best["key"])
    except Exception:
        return None

    attachment = None
    for child in kids:
        data = child.get("data", child)
        if data.get("itemType") != "attachment":
            continue
        title = (data.get("title") or "").lower()
        content_type = (data.get("contentType") or "").lower()
        if "pdf" in title or "pdf" in content_type:
            attachment = {
                "key": child.get("key") or data.get("key"),
                "title": data.get("title"),
                "contentType": data.get("contentType"),
            }
            break
    if not attachment:
        return None

    return {
        "paper_id": paper["id"],
        "zotero_item_key": best["key"],
        "zotero_item_title": best.get("title"),
        "match_score": round(best_score, 3),
        "attachment_key": attachment["key"],
        "attachment_title": attachment.get("title"),
        "zotero_open_pdf": f"zotero://open-pdf/library/items/{attachment['key']}",
        "zotero_select": f"zotero://select/library/items/{best['key']}",
    }


def main() -> None:
    mapping = {}
    for paper in cards.PAPERS:
        found = find_attachment(paper)
        if found:
            mapping[paper["id"]] = found
            print(f"MATCH {paper['id']} -> {found['attachment_key']} {found['match_score']}")
        else:
            print(f"MISS  {paper['id']}")
    OUT.write_text(json.dumps(mapping, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"wrote {OUT} ({len(mapping)} matches)")


if __name__ == "__main__":
    main()
