#!/usr/bin/env python3
"""Expand the T15 Tianyancha district-month count panel.

This is intentionally idempotent: existing rows and nonblank counts are left
unchanged, and only missing city/district/month rows are appended.
"""

from __future__ import annotations

import csv
import shutil
from collections import Counter
from datetime import datetime
from pathlib import Path


DATA_DIR = Path(__file__).resolve().parent
CSV_PATH = DATA_DIR / "T15_广东区县_软件业新设_取数表_2024-01至2026-05.csv"
PROGRESS_PATH = DATA_DIR / "T15_天眼查取数进度_20260625.md"

FIELDNAMES = [
    "city",
    "district",
    "role",
    "note",
    "year_month",
    "sw_all_new",
    "sw_opc_new",
    "placebo_nonai_opc_new",
]

TARGETS = [
    {
        "city": "佛山",
        "districts": ["禅城区", "南海区", "顺德区", "三水区", "高明区"],
        "role": "control",
        "note": "扩市新增;无early strict clean;佛山高新区/桂城/市级数字政府AI线索待核",
    },
    {
        "city": "东莞",
        "districts": ["东莞市"],
        "role": "control",
        "note": "扩市新增;无常规区县;先用市级聚合;松山湖/滨海湾/镇街线索待核",
    },
    {
        "city": "珠海",
        "districts": ["香洲区", "斗门区", "金湾区"],
        "role": "control",
        "note": "扩市新增;无early strict clean;横琴/高新区/市级应用场景线索待核",
    },
    {
        "city": "惠州",
        "districts": ["惠城区", "惠阳区", "博罗县", "惠东县", "龙门县"],
        "role": "control",
        "note": "扩市新增;无early strict clean;仲恺/大亚湾/市级AI场景线索待核",
    },
    {
        "city": "杭州",
        "districts": [
            "上城区",
            "拱墅区",
            "西湖区",
            "滨江区",
            "萧山区",
            "余杭区",
            "临平区",
            "钱塘区",
            "富阳区",
            "临安区",
            "桐庐县",
            "淳安县",
            "建德市",
        ],
        "role": "control",
        "note": "扩省新增;dose policy pending;重点核滨江/余杭/西湖",
    },
    {
        "city": "苏州",
        "districts": [
            "姑苏区",
            "虎丘区",
            "吴中区",
            "相城区",
            "吴江区",
            "苏州工业园区",
            "常熟市",
            "张家港市",
            "昆山市",
            "太仓市",
        ],
        "role": "control",
        "note": "扩省新增;dose policy pending;重点核苏州工业园区/吴中/相城",
    },
    {
        "city": "上海",
        "districts": [
            "黄浦区",
            "徐汇区",
            "长宁区",
            "静安区",
            "普陀区",
            "虹口区",
            "杨浦区",
            "闵行区",
            "宝山区",
            "嘉定区",
            "浦东新区",
            "金山区",
            "松江区",
            "青浦区",
            "奉贤区",
            "崇明区",
        ],
        "role": "control",
        "note": "扩省新增;dose policy pending;重点核徐汇/浦东/杨浦/闵行/张江",
    },
]


def read_rows() -> list[dict[str, str]]:
    with CSV_PATH.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDNAMES:
            raise RuntimeError(f"Unexpected fields: {reader.fieldnames}")
        return list(reader)


def write_rows(rows: list[dict[str, str]]) -> None:
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup = CSV_PATH.with_name(f"{CSV_PATH.stem}.backup_{stamp}.csv")
    shutil.copy2(CSV_PATH, backup)
    with CSV_PATH.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)
    print(f"backup={backup}")


def append_progress(text: str) -> None:
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if not PROGRESS_PATH.exists():
        PROGRESS_PATH.write_text(
            "# T15 天眼查取数进度\n\n"
            "- 面板口径：一行 = 地区 x 月；计数列仍为 sw_all_new / sw_opc_new / placebo_nonai_opc_new。\n"
            "- 天眼查取数前必须核对行业、地区、成立年月、组织机构芯片。\n"
            "- 本文件用于长任务断点续跑；上下文丢失时先读这里。\n\n",
            encoding="utf-8",
        )
    with PROGRESS_PATH.open("a", encoding="utf-8") as f:
        f.write(f"\n## {stamp}\n\n{text}\n")


def main() -> None:
    rows = read_rows()
    months = []
    for row in rows:
        ym = row["year_month"]
        if ym not in months:
            months.append(ym)

    existing_keys = {(r["city"], r["district"], r["year_month"]) for r in rows}
    new_rows = []
    for target in TARGETS:
        for district in target["districts"]:
            for month in months:
                key = (target["city"], district, month)
                if key in existing_keys:
                    continue
                new_rows.append(
                    {
                        "city": target["city"],
                        "district": district,
                        "role": target["role"],
                        "note": target["note"],
                        "year_month": month,
                        "sw_all_new": "",
                        "sw_opc_new": "",
                        "placebo_nonai_opc_new": "",
                    }
                )
                existing_keys.add(key)

    if new_rows:
        rows.extend(new_rows)
        write_rows(rows)

    city_counts = Counter(r["city"] for r in rows)
    filled_counts = {
        col: sum(1 for r in rows if r[col].strip())
        for col in ["sw_all_new", "sw_opc_new", "placebo_nonai_opc_new"]
    }

    summary_lines = [
        f"- 扩表新增行：{len(new_rows)}",
        f"- 扩表后总行数：{len(rows)}",
        "- 城市行数：" + "；".join(f"{k}={v}" for k, v in city_counts.items()),
        "- 非空计数：" + "；".join(f"{k}={v}" for k, v in filled_counts.items()),
        "- 东莞暂以 `东莞市` 市级聚合行入表；若天眼查可稳定筛镇街，再另拆镇街面板。",
        "- 新增城市默认 `role=control`，真实政策剂量以后由 policy_event 表连接，不在取数表里硬标 treated。",
    ]
    append_progress("\n".join(summary_lines))

    print("\n".join(summary_lines))


if __name__ == "__main__":
    main()
