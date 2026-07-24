#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenGod·小说创作 规划审阅
读取某章的 故事梗概.md（因果链）与 大纲.md（场景卡），生成审阅页。
用法:
  python review.py --project <dir> --vol vol-01 --ch ch-0001
大纲.md 格式约定（AI 撰写时遵守）:
  用 '### 场景N：标题' 分隔每个场景；其下为场景描述。
  若无 ### 标题，则按空行切分为场景。
"""
import argparse
import os
import re


def read(p):
    if os.path.isfile(p):
        with open(p, encoding="utf-8") as f:
            return f.read()
    return ""


def parse_scenes(outline):
    # 优先按 ### 或 ## 标题切分
    chunks = re.split(r"\n#{1,3}\s+", outline)
    scenes = []
    for i, c in enumerate(chunks):
        c = c.strip()
        if not c:
            continue
        # 第一行为标题，其余为正文
        parts = c.split("\n", 1)
        title = parts[0].strip()
        body = parts[1].strip() if len(parts) > 1 else ""
        scenes.append((title, body))
    if not scenes:
        # 退化为按空行切分
        for i, blk in enumerate(re.split(r"\n\s*\n", outline)):
            blk = blk.strip()
            if blk:
                scenes.append((f"场景{i+1}", blk))
    return scenes


def parse_chain(summary):
    # 按句号/问号/感叹号切句，作为因果链节点
    sents = re.split(r"(?<=[。！？])", summary)
    return [s.strip() for s in sents if s.strip()]


def render(project, vol, ch, summary, scenes):
    chain = parse_chain(summary)
    flow = "".join(
        f'<div class="node"><span class="idx">{i+1}</span>{s}</div>'
        f'<div class="arrow">↓</div>' for i, s in enumerate(chain)) if chain else '<div class="muted">（无故事梗概）</div>'
    cards = "".join(
        f'<div class="card"><div class="ct">{t}</div><div class="cb">{b}</div></div>'
        for t, b in scenes) or '<div class="muted">（无大纲场景）</div>'
    return f"""<!doctype html><html lang="zh"><head><meta charset="utf-8">
<title>章节规划审阅</title><style>
body{{font-family:system-ui,'PingFang SC','Microsoft YaHei';background:#f7f8fa;color:#222;padding:28px;margin:0;}}
.wrap{{max-width:820px;margin:auto;}}
h1{{font-size:20px;margin:0 0 4px;}}
.sub{{color:#888;font-size:13px;margin-bottom:18px;}}
.sec{{font-size:14px;font-weight:700;color:#5B8FF9;margin:22px 0 10px;}}
.node{{background:#fff;border:1px solid #e6e9ef;border-left:4px solid #5B8FF9;border-radius:8px;padding:10px 14px;font-size:14px;margin:4px 0;}}
.idx{{display:inline-block;width:20px;height:20px;line-height:20px;text-align:center;background:#5B8FF9;color:#fff;border-radius:50%;font-size:12px;margin-right:8px;}}
.arrow{{text-align:center;color:#c0c4cc;font-size:12px;}}
.card{{background:#fff;border:1px solid #eef0f4;border-radius:10px;padding:14px 16px;margin:10px 0;box-shadow:0 2px 8px rgba(0,0,0,.04);}}
.ct{{font-weight:700;font-size:15px;margin-bottom:6px;}}
.cb{{font-size:14px;color:#444;line-height:1.7;white-space:pre-wrap;}}
.muted{{color:#aaa;font-size:13px;}}
</style></head><body><div class="wrap">
<h1>章节规划审阅</h1><div class="sub">{vol} / {ch}</div>
<div class="sec">因果链（故事梗概）</div>
{flow}
<div class="sec">场景卡片（双层大纲）</div>
{cards}
</div></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=".")
    ap.add_argument("--vol", required=True)
    ap.add_argument("--ch", required=True)
    args = ap.parse_args()
    cdir = os.path.join(args.project, "chapters", args.vol, args.ch)
    if not os.path.isdir(cdir):
        print(f"✗ 章节目录不存在: {cdir}")
        return
    summary = read(os.path.join(cdir, "故事梗概.md"))
    outline = read(os.path.join(cdir, "大纲.md"))
    html = render(args.project, args.vol, args.ch, summary, parse_scenes(outline))
    out = os.path.join(cdir, "审阅.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✓ 审阅页已生成: {out}（{len(parse_chain(summary))} 个因果节点, {len(parse_scenes(outline))} 张场景卡）")


if __name__ == "__main__":
    main()
