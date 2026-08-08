#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenGod·小说创作 读者反馈内化 (feedback-ingest)
在 <project>/memory/feedback.json 中结构化登记读者反馈，并可生成「待内化摘要」，
供 AI 在返修 / 下一章撰写时主动吸收——把读者声音变成可执行的改稿清单。

用法:
  python feedback.py --project <dir> add --ch 5 --type negative --text "节奏太慢"
  python feedback.py --project <dir> list [--open]
  python feedback.py --project <dir> digest
  python feedback.py --project <dir> resolve --id fb-3 --ch 12
类型(type): positive | negative | bug | plot | style | character
"""
import argparse
import json
import os
from datetime import datetime

VALID_TYPES = ["positive", "negative", "bug", "plot", "style", "character"]
TYPE_CN = {
    "positive": "好评", "negative": "差评", "bug": "硬伤",
    "plot": "剧情", "style": "文风", "character": "人物",
}


def fpath(project):
    return os.path.join(project, "memory", "feedback.json")


def load(project):
    p = fpath(project)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {"items": []}


def save(project, data):
    mp = os.path.join(project, "memory")
    os.makedirs(mp, exist_ok=True)
    with open(fpath(project), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _next_id(items):
    n = max([int(x["id"].split("-")[-1]) for x in items if x["id"].startswith("fb-")] + [0])
    return f"fb-{n+1}"


def cmd_add(args):
    if args.type not in VALID_TYPES:
        print("✗ type 必须是: " + " | ".join(VALID_TYPES))
        return
    data = load(args.project)
    item = {
        "id": _next_id(data["items"]),
        "ch": args.ch,
        "type": args.type,
        "text": args.text,
        "status": "open",
        "created": datetime.now().strftime("%Y-%m-%d"),
        "resolved_ch": None,
    }
    data["items"].append(item)
    save(args.project, data)
    print(f"✓ 已入库反馈 {item['id']}（第{args.ch}章 · {TYPE_CN[args.type]}）：{args.text}")


def cmd_list(args):
    data = load(args.project)
    items = data["items"]
    if not items:
        print("无反馈记录")
        return
    if args.open:
        items = [i for i in items if i["status"] == "open"]
    print(f"共 {len(items)} 条反馈" + ("（仅未处理）" if args.open else "") + "：")
    for it in sorted(items, key=lambda x: x["ch"]):
        mark = "○" if it["status"] == "open" else "✓"
        print(f"  {mark} {it['id']} [第{it['ch']}章·{TYPE_CN[it['type']]}] {it['text']}")


def cmd_digest(args):
    data = load(args.project)
    open_items = [i for i in data["items"] if i["status"] == "open"]
    if not open_items:
        print("✅ 无待内化反馈")
        return
    by_type = {}
    for it in open_items:
        by_type.setdefault(it["type"], []).append(it)
    print(f"📥 待内化反馈 {len(open_items)} 条（AI 返修/续写时优先处理）：")
    for t in VALID_TYPES:
        arr = by_type.get(t)
        if not arr:
            continue
        print(f"\n  ▌{TYPE_CN[t]}（{len(arr)}）")
        for it in sorted(arr, key=lambda x: x["ch"]):
            print(f"    · 第{it['ch']}章：{it['text']}")
    print("\n  → 建议：差评/硬伤优先在下一章修正；文风/人物类可在返修阶段统一调整。")


def cmd_resolve(args):
    data = load(args.project)
    for it in data["items"]:
        if it["id"] == args.id:
            it["status"] = "resolved"
            it["resolved_ch"] = args.ch
            save(args.project, data)
            print(f"✓ {args.id} 标记为已内化（第 {args.ch} 章）")
            return
    print(f"✗ 未找到反馈: {args.id}")


def main():
    ap = argparse.ArgumentParser(description="OpenGod 读者反馈内化")
    ap.add_argument("--project", default=".")
    sub = ap.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add")
    a.add_argument("--ch", type=int, required=True)
    a.add_argument("--type", required=True)
    a.add_argument("--text", required=True)
    a.set_defaults(func=cmd_add)

    l = sub.add_parser("list")
    l.add_argument("--open", action="store_true")
    l.set_defaults(func=cmd_list)

    sub.add_parser("digest").set_defaults(func=cmd_digest)

    r = sub.add_parser("resolve")
    r.add_argument("--id", required=True)
    r.add_argument("--ch", type=int, required=True)
    r.set_defaults(func=cmd_resolve)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
