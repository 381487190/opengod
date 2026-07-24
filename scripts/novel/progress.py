#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenGod·小说创作 进度可视化
扫描 <project>/chapters/ 下所有 正文.md，统计每卷字数，生成 progress.html 饼图。
用法: python progress.py --project <dir>
"""
import argparse
import os
import re

CN_RE = re.compile(r"[一-鿿]")


def count_cn(text):
    return len(CN_RE.findall(text))


def collect(project):
    root = os.path.join(project, "chapters")
    data = {}
    if not os.path.isdir(root):
        return data
    for vol in sorted(os.listdir(root)):
        vpath = os.path.join(root, vol)
        if not os.path.isdir(vpath):
            continue
        total = 0
        chs = 0
        for ch in sorted(os.listdir(vpath)):
            cpath = os.path.join(vpath, ch, "正文.md")
            if os.path.isfile(cpath):
                with open(cpath, encoding="utf-8") as f:
                    total += count_cn(f.read())
                chs += 1
        if chs:
            data[vol] = {"words": total, "chapters": chs}
    return data


def render_html(data, project):
    labels = list(data.keys())
    words = [data[k]["words"] for k in labels]
    chs = [data[k]["chapters"] for k in labels]
    total = sum(words)
    colors = ["#5B8FF9", "#61DDAA", "#F6BD16", "#E8684A", "#9270CA",
              "#FF9D4D", "#269A99", "#FF99C3"]
    slices = []
    for i, (lb, w) in enumerate(zip(labels, words)):
        pct = (w / total * 100) if total else 0
        slices.append((lb, w, chs[i], round(pct, 1), colors[i % len(colors)]))
    rows = "\n".join(
        f'<div class="row"><span class="dot" style="background:{c}"></span>'
        f'{lb} — {w} 字 / {ch} 章 ({p}%)</div>'
        for lb, w, ch, p, c in slices)
    return f"""<!doctype html><html lang="zh"><head><meta charset="utf-8">
<title>创作进度</title><style>
body{{font-family:system-ui,'PingFang SC','Microsoft YaHei';background:#f7f8fa;color:#222;padding:32px;}}
.card{{max-width:760px;margin:auto;background:#fff;border-radius:14px;padding:28px;box-shadow:0 4px 20px rgba(0,0,0,.06);}}
h1{{margin:0 0 4px;font-size:22px;}}
.sub{{color:#888;font-size:13px;margin-bottom:20px;}}
.pie{{width:220px;height:220px;border-radius:50%;margin:0 auto 24px;}}
.row{{display:flex;align-items:center;gap:8px;padding:7px 0;font-size:14px;border-bottom:1px solid #f0f0f0;}}
.dot{{width:12px;height:12px;border-radius:50%;display:inline-block;}}
.big{{font-size:30px;font-weight:700;color:#5B8FF9;}}
</style></head><body><div class="card">
<h1>创作进度</h1><div class="sub">{os.path.basename(os.path.abspath(project))} · 共 {total} 字</div>
<div class="pie" style="background:conic-gradient({','.join(f'{c} {sum(words[:i])/total*360 if total else 0}deg {sum(words[:i+1])/total*360 if total else 0}deg' for i,(lb,w,ch,p,c) in enumerate(slices))})"></div>
<div class="big">{total}</div><div class="sub">总字数</div>
<div style="margin-top:18px">{rows}</div>
</div></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=".")
    args = ap.parse_args()
    data = collect(args.project)
    if not data:
        print("未找到 chapters/ 下的 正文.md")
        return
    html = render_html(data, args.project)
    out = os.path.join(args.project, "progress.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    total = sum(v["words"] for v in data.values())
    print(f"✓ 进度页已生成: {out}（总 {total} 字，{len(data)} 卷）")


if __name__ == "__main__":
    main()
