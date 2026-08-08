#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenGod·小说创作 轻量脚手架 (scaffold)
为「不想走完整 7 阶段工程流」的用户，一键创建与 OpenGod novel 模块兼容的项目骨架，
支持快速写章与状态查看。生成的结构与 consistency/knowledge/progress 等重脚本完全兼容，
后续可无缝升级到完整工程流。

用法:
  python scaffold.py init "我的小说名" [--template <CLAUDE.md路径>]
  python scaffold.py --project <dir> write --vol vol-01 --ch ch-0001 --file chapter.txt
  python scaffold.py --project <dir> write --vol vol-01 --ch ch-0001 --text "正文..."
  python scaffold.py --project <dir> status
"""
import argparse
import json
import os
import re
import shutil
import sys

CN_RE = re.compile(r"[一-鿿]")


def count_cn(text):
    return len(CN_RE.findall(text))


def safe_name(name):
    if not name:
        return None
    if ".." in name or "/" in name or "\\" in name:
        return None
    return name.strip()


def cmd_init(args):
    name = safe_name(args.title)
    if not name:
        print("❌ 书名不能包含 ../ 或路径分隔符")
        return
    root = os.path.join(args.dir, name)
    if os.path.exists(root):
        print(f"❌ 项目已存在: {root}")
        return
    os.makedirs(os.path.join(root, "memory"), exist_ok=True)
    os.makedirs(os.path.join(root, "chapters", "vol-01", "ch-0001"), exist_ok=True)

    # CLAUDE.md：优先用用户指定模板，否则写最小基线
    if args.template and os.path.isfile(args.template):
        shutil.copy2(args.template, os.path.join(root, "CLAUDE.md"))
    else:
        with open(os.path.join(root, "CLAUDE.md"), "w", encoding="utf-8") as f:
            f.write("# 风格基线\n\n> 由 OpenGod scaffold 初始化，后续可在讨论阶段补全。\n\n"
                    "## 题材 / 受众\n- \n\n## 基调\n- \n\n## 目标字数\n- \n")
    # 初始化知识图谱
    with open(os.path.join(root, "memory", "_graph.json"), "w", encoding="utf-8") as f:
        json.dump({"entities": {}}, f, ensure_ascii=False, indent=2)
    with open(os.path.join(root, "memory", "_index.json"), "w", encoding="utf-8") as f:
        json.dump({}, f, ensure_ascii=False, indent=2)
    # 首章占位
    with open(os.path.join(root, "chapters", "vol-01", "ch-0001", "正文.md"),
              "w", encoding="utf-8") as f:
        f.write("# 第 1 章\n\n（在此撰写正文，或用 scaffold write --file 写入）\n")

    print(f"✅ 轻量项目已创建: {root}")
    print("   结构: CLAUDE.md + memory/(_graph.json,_index.json) + chapters/vol-01/ch-0001/正文.md")
    print("   后续可随时用 /novel-discuss、knowledge.py、consistency.py 升级为完整工程流。")


def cmd_write(args):
    project = args.project
    ch_dir = os.path.join(project, "chapters", args.vol, args.ch)
    if not os.path.isdir(ch_dir):
        print(f"❌ 章节目录不存在: chapters/{args.vol}/{args.ch}（先 init 或手动建）")
        return
    target = os.path.join(ch_dir, "正文.md")
    if args.file:
        try:
            text = open(args.file, encoding="utf-8").read()
        except Exception as e:
            print(f"❌ 无法读取文件: {e}")
            return
    else:
        text = args.text or ""
    if not text.strip():
        print("❌ 正文为空（用 --file 或 --text 提供）")
        return
    with open(target, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"✅ 已写入 {target}（{count_cn(text)} 字）")


def cmd_status(args):
    project = args.project
    root = os.path.join(project, "chapters")
    vols = {}
    total = 0
    ch_total = 0
    if os.path.isdir(root):
        for vol in sorted(os.listdir(root)):
            vpath = os.path.join(root, vol)
            if not os.path.isdir(vpath):
                continue
            words = 0
            chs = 0
            for ch in sorted(os.listdir(vpath)):
                cp = os.path.join(vpath, ch, "正文.md")
                if os.path.isfile(cp):
                    words += count_cn(open(cp, encoding="utf-8").read())
                    chs += 1
            if chs:
                vols[vol] = (words, chs)
                total += words
                ch_total += chs
    print(f"📊 {os.path.basename(os.path.abspath(project))} 状态：")
    print(f"   总字数：{total} · 章节数：{ch_total} · 卷数：{len(vols)}")
    for v, (w, c) in vols.items():
        print(f"   {v}：{w} 字 / {c} 章")
    # 伏笔 / 反馈概要
    fs = os.path.join(project, "memory", "foreshadowing.json")
    if os.path.exists(fs):
        items = json.load(open(fs, encoding="utf-8")).get("items", [])
        pending = sum(1 for x in items if x["status"] != "paid")
        print(f"   伏笔：共 {len(items)} 条，待回收 {pending} 条")
    fb = os.path.join(project, "memory", "feedback.json")
    if os.path.exists(fb):
        items = json.load(open(fb, encoding="utf-8")).get("items", [])
        open_fb = sum(1 for x in items if x["status"] == "open")
        print(f"   反馈：共 {len(items)} 条，待内化 {open_fb} 条")


def main():
    ap = argparse.ArgumentParser(description="OpenGod 轻量小说脚手架")
    ap.add_argument("--project", default=".")
    sub = ap.add_subparsers(dest="cmd", required=True)

    i = sub.add_parser("init")
    i.add_argument("title", help="书名（将作为项目目录名）")
    i.add_argument("--dir", default=".", help="父目录（默认当前目录）")
    i.add_argument("--template", default=None, help="CLAUDE.md 模板路径（可选）")
    i.set_defaults(func=cmd_init)

    w = sub.add_parser("write")
    w.add_argument("--vol", default="vol-01")
    w.add_argument("--ch", default="ch-0001")
    w.add_argument("--file", default=None)
    w.add_argument("--text", default=None)
    w.set_defaults(func=cmd_write)

    sub.add_parser("status").set_defaults(func=cmd_status)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
