#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenGod·小说创作 知识图谱
维护 <project>/memory/_graph.json 与 memory/_index.json。
用法:
  python knowledge.py --project <dir> add --type characters --name 叶秋 \
      --attrs '{"性别":"男","目标":"复仇"}' --rels '[{"to":"王虎","type":"仇敌"}]'
  python knowledge.py --project <dir> search --name 叶秋
  python knowledge.py --project <dir> search --type factions
  python knowledge.py --project <dir> update --name 叶秋 --attrs '{"年龄":19}'
  python knowledge.py --project <dir> relations --name 叶秋
  python knowledge.py --project <dir> list
  python knowledge.py --project <dir> init
"""
import argparse
import json
import os
import sys

VALID_TYPES = ["characters", "locations", "factions", "items", "concepts"]


def gpath(project):
    return os.path.join(project, "memory", "_graph.json")


def ipath(project):
    return os.path.join(project, "memory", "_index.json")


def load(project):
    p = gpath(project)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {"entities": {}}


def save(project, data):
    mp = os.path.join(project, "memory")
    os.makedirs(mp, exist_ok=True)
    with open(gpath(project), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    # 重建索引
    idx = {}
    for k, v in data["entities"].items():
        idx[k] = {"type": v.get("type"), "tier": v.get("attrs", {}).get("阵营") or v.get("attrs", {}).get("稀有度")}
    with open(ipath(project), "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, indent=2)


def parse_kv(s):
    if not s:
        return {}
    # 兼容单引号（用户手敲最常见）：把 Python 风格单引号转成 JSON 双引号
    if s.strip().startswith("{"):
        s = s.strip()
        # 简单但健壮：单引号键/值 → 双引号
        import re as _re
        # 处理 { 'key' : 'value' } 形式：先转键，再转值
        s = _re.sub(r"'([^']*)'\s*:", r'"\1":', s)
        s = _re.sub(r":\s*'([^']*)'", r':"\1"', s)
        # 处理数组 [{'to':'x','type':'y'}]
        s = _re.sub(r"'([^']*)'", r'"\1"', s)
    try:
        return json.loads(s)
    except json.JSONDecodeError:
        # 最终兜底：eval 解析 Python 字面量（安全场景：仅本脚本输入）
        import ast
        return ast.literal_eval(s)


def cmd_init(args):
    data = load(args.project)
    save(args.project, data)
    print("知识图谱已初始化:", gpath(args.project))


def cmd_add(args):
    data = load(args.project)
    attrs = parse_kv(args.attrs)
    rels = parse_kv(args.rels) if args.rels else []
    if args.name in data["entities"]:
        print(f"⚠ 实体已存在: {args.name}（用 update 修改）")
        return
    data["entities"][args.name] = {
        "type": args.type,
        "attrs": attrs,
        "relations": rels,
    }
    save(args.project, data)
    print(f"✓ 已添加: {args.name} ({args.type})")


def cmd_update(args):
    data = load(args.project)
    if args.name not in data["entities"]:
        print(f"✗ 不存在: {args.name}")
        return
    data["entities"][args.name]["attrs"].update(parse_kv(args.attrs))
    if args.rels:
        data["entities"][args.name]["relations"].extend(parse_kv(args.rels))
    save(args.project, data)
    print(f"✓ 已更新: {args.name}")


def cmd_search(args):
    data = load(args.project)
    res = []
    for k, v in data["entities"].items():
        if args.name and args.name in k:
            res.append((k, v))
        elif args.type and v.get("type") == args.type:
            res.append((k, v))
    if not res:
        print("无匹配")
        return
    for k, v in res:
        print(f"- {k} [{v.get('type')}] {json.dumps(v.get('attrs',{}), ensure_ascii=False)}")


def cmd_relations(args):
    data = load(args.project)
    v = data["entities"].get(args.name)
    if not v:
        print("不存在")
        return
    for r in v.get("relations", []):
        print(f"  {args.name} --{r.get('type')}--> {r.get('to')}")


def cmd_list(args):
    data = load(args.project)
    if not data["entities"]:
        print("图谱为空")
        return
    by_type = {}
    for k, v in data["entities"].items():
        by_type.setdefault(v.get("type"), []).append(k)
    for t, names in by_type.items():
        print(f"[{t}] {len(names)} 个: {', '.join(names)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=".")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("init"); p.set_defaults(func=cmd_init)
    a = sub.add_parser("add")
    a.add_argument("--type", required=True, choices=VALID_TYPES)
    a.add_argument("--name", required=True)
    a.add_argument("--attrs", default="{}")
    a.add_argument("--rels", default=None)
    a.set_defaults(func=cmd_add)
    u = sub.add_parser("update")
    u.add_argument("--name", required=True)
    u.add_argument("--attrs", default="{}")
    u.add_argument("--rels", default=None)
    u.set_defaults(func=cmd_update)
    s = sub.add_parser("search")
    s.add_argument("--name", default=None)
    s.add_argument("--type", default=None, choices=VALID_TYPES)
    s.set_defaults(func=cmd_search)
    r = sub.add_parser("relations")
    r.add_argument("--name", required=True)
    r.set_defaults(func=cmd_relations)
    l = sub.add_parser("list"); l.set_defaults(func=cmd_list)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
