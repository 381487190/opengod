#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenGod·小说创作 伏笔追踪 (foreshadow-tracker)
在 <project>/memory/foreshadowing.json 中结构化登记伏笔：
  种植章(plant_ch) / 回收章(payoff_ch 预期) / 关联实体 / 状态(pending|paid|abandoned)
比纯文本 grep 强：可追踪「已种未收」「预期在此回收」「逾期未收」，并可挂知识图谱实体。

用法:
  python foreshadowing.py --project <dir> add \
      --plant-ch 3 --payoff-ch 12 --desc "祖传玉佩暗藏地图" --related 叶秋
  python foreshadowing.py --project <dir> list
  python foreshadowing.py --project <dir> check --ch 11
  python foreshadowing.py --project <dir> resolve --id fs-1 --ch 12
  python foreshadowing.py --project <dir> remove --id fs-2
"""
import argparse
import json
import os
from datetime import datetime


def fpath(project):
    return os.path.join(project, "memory", "foreshadowing.json")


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
    n = max([int(x["id"].split("-")[-1]) for x in items if x["id"].startswith("fs-")] + [0])
    return f"fs-{n+1}"


def cmd_add(args):
    data = load(args.project)
    item = {
        "id": _next_id(data["items"]),
        "plant_ch": args.plant_ch,
        "payoff_ch": args.payoff_ch,
        "desc": args.desc,
        "related": args.related or "",
        "status": "pending",
        "paid_ch": None,
        "note": "",
        "created": datetime.now().strftime("%Y-%m-%d"),
    }
    data["items"].append(item)
    save(args.project, data)
    print(f"✓ 已登记伏笔 {item['id']}（种植章 {item['plant_ch']}"
          + (f" → 预期回收章 {item['payoff_ch']}" if item['payoff_ch'] else "")
          + (f" · 关联「{item['related']}」" if item['related'] else "") + "）")


def _status_mark(it, now_ch):
    if it["status"] == "paid":
        return "已收"
    if it["status"] == "abandoned":
        return "弃"
    # pending
    if it["payoff_ch"] and now_ch > it["payoff_ch"]:
        return "⚠逾期"
    return "待收"


def cmd_list(args):
    data = load(args.project)
    items = data["items"]
    if not items:
        print("无伏笔记录")
        return
    print(f"共 {len(items)} 条伏笔：")
    for it in sorted(items, key=lambda x: x["plant_ch"]):
        rel = f" · {it['related']}" if it["related"] else ""
        pay = f"→{it['payoff_ch']}" if it["payoff_ch"] else "→?"
        print(f"  {it['id']} [种{it['plant_ch']}{pay}] {_status_mark(it, 10**9)} "
              f"{it['desc']}{rel}")


def cmd_check(args):
    data = load(args.project)
    ch = args.ch
    planted = [it for it in data["items"] if it["plant_ch"] <= ch]
    pending = [it for it in planted if it["status"] != "paid"]
    # 预期在此章附近回收（payoff 在 [ch-2, ch+3] 且仍 pending）
    due = [it for it in pending
           if it["payoff_ch"] and ch - 2 <= it["payoff_ch"] <= ch + 3]
    print(f"📖 截至第 {ch} 章：")
    print(f"  已种下伏笔 {len(planted)} 条，其中待回收 {len(pending)} 条")
    overdue = [it for it in pending if it["payoff_ch"] and ch > it["payoff_ch"]]
    if overdue:
        print(f"  ⚠ 逾期未收 {len(overdue)} 条：")
        for it in overdue:
            print(f"    {it['id']} 种{it['plant_ch']}→预期{it['payoff_ch']}：{it['desc']}")
    if due:
        print(f"  🎯 应在本章附近回收 {len(due)} 条：")
        for it in due:
            print(f"    {it['id']} 预期{it['payoff_ch']}：{it['desc']}")
    if not pending:
        print("  ✅ 当前无待回收伏笔")


def cmd_resolve(args):
    data = load(args.project)
    for it in data["items"]:
        if it["id"] == args.id:
            it["status"] = "paid"
            it["paid_ch"] = args.ch
            save(args.project, data)
            print(f"✓ {args.id} 标记为已回收（第 {args.ch} 章）")
            return
    print(f"✗ 未找到伏笔: {args.id}")


def cmd_remove(args):
    data = load(args.project)
    before = len(data["items"])
    data["items"] = [it for it in data["items"] if it["id"] != args.id]
    if len(data["items"]) == before:
        print(f"✗ 未找到伏笔: {args.id}")
        return
    save(args.project, data)
    print(f"✓ 已删除 {args.id}")


def main():
    ap = argparse.ArgumentParser(description="OpenGod 伏笔追踪")
    ap.add_argument("--project", default=".")
    sub = ap.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add")
    a.add_argument("--plant-ch", type=int, required=True)
    a.add_argument("--payoff-ch", type=int, default=None)
    a.add_argument("--desc", required=True)
    a.add_argument("--related", default=None)
    a.set_defaults(func=cmd_add)

    sub.add_parser("list").set_defaults(func=cmd_list)

    c = sub.add_parser("check")
    c.add_argument("--ch", type=int, required=True)
    c.set_defaults(func=cmd_check)

    r = sub.add_parser("resolve")
    r.add_argument("--id", required=True)
    r.add_argument("--ch", type=int, required=True)
    r.set_defaults(func=cmd_resolve)

    rm = sub.add_parser("remove")
    rm.add_argument("--id", required=True)
    rm.set_defaults(func=cmd_remove)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
