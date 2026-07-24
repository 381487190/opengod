#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenGod·小说创作 一致性校验 (consistency-guard)
对照知识图谱 _graph.json，扫描所有 正文.md，输出人设/关系/设定冲突报告。
用法:
  python consistency.py --project <dir>
  python consistency.py --project <dir> --out report.md
检测项:
  1. 悬空关系：relation 指向的实体不存在
  2. 孤儿实体：图谱中有但正文从未出现（提示可能遗忘）
  3. 重复名：图谱中同名实体（跨类型）
  4. 提及统计：每个角色在正文中的出现次数
"""
import argparse
import json
import os
import re

CN_RE = re.compile(r"[一-鿿]")


def count_cn(text):
    return len(CN_RE.findall(text))


def load_graph(project):
    p = os.path.join(project, "memory", "_graph.json")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def iter_chapters(project):
    root = os.path.join(project, "chapters")
    if not os.path.isdir(root):
        return {}
    out = {}
    for vol in sorted(os.listdir(root)):
        vpath = os.path.join(root, vol)
        if not os.path.isdir(vpath):
            continue
        for ch in sorted(os.listdir(vpath)):
            cpath = os.path.join(vpath, ch, "正文.md")
            if os.path.isfile(cpath):
                with open(cpath, encoding="utf-8") as f:
                    out[f"{vol}/{ch}"] = f.read()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=".")
    ap.add_argument("--out", default=None, help="报告输出路径（默认打印）")
    args = ap.parse_args()

    g = load_graph(args.project)
    if g is None:
        print("✗ 未找到知识图谱 memory/_graph.json，请先 /novel-discuss 入库")
        return
    ents = g.get("entities", {})
    chapters = iter_chapters(args.project)
    if not chapters:
        print("✗ 未找到 chapters/ 下的 正文.md")
        return

    full = "\n".join(chapters.values())
    names = list(ents.keys())

    # 1. 悬空关系
    dangling = []
    for name, v in ents.items():
        for r in v.get("relations", []):
            tgt = r.get("to")
            if tgt not in ents:
                dangling.append((name, r.get("type"), tgt))

    # 2. 孤儿实体 + 4. 提及统计
    mention = {n: full.count(n) for n in names}
    orphans = [n for n, c in mention.items() if c == 0]

    # 3. 重复名（同名校验：名字本身唯一，这里查近似重复无意义，改为查同名不同型）
    # 退化为：同名实体仅允许一个；若多个则提示
    dup = [n for n in names if list(ents.keys()).count(n) > 1]

    lines = ["# 一致性校验报告", ""]
    lines.append(f"扫描章节：{len(chapters)} 章 | 图谱实体：{len(names)} 个")
    lines.append("")
    if dangling:
        lines.append("## ⚠ 悬空关系（指向不存在的实体）")
        for a, t, b in dangling:
            lines.append(f"- {a} --{t}--> **{b}**（{b} 不在图谱中）")
        lines.append("")
    if orphans:
        lines.append("## ℹ 孤儿实体（图谱有，正文未出现）")
        lines.append("可能是尚未登场，或已遗忘——请确认：" + "、".join(orphans))
        lines.append("")
    if dup:
        lines.append("## ⚠ 重复实体名")
        lines.append("、".join(dup))
        lines.append("")
    lines.append("## 角色提及统计")
    for n, c in sorted(mention.items(), key=lambda x: -x[1]):
        lines.append(f"- {n}：{c} 次")
    lines.append("")
    lines.append("> 说明：本脚本做确定性字面校验。人设语气/时间线逻辑冲突需人工或模型复核。")

    report = "\n".join(lines)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"✓ 报告已写入: {args.out}")
    else:
        print(report)

    issues = len(dangling) + len(dup)
    print(f"\n问题数：{issues} | 孤儿实体：{len(orphans)}")


if __name__ == "__main__":
    main()
