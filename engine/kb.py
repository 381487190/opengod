# -*- coding: utf-8 -*-
"""OpenGod 智商增强引擎 v12 — L4 知识库记忆层（SQLite FTS5）

把 opengod 的 43 个模块文档（modules/*.md）切块入库，按任务语义检索（BM25），
把相关模块经验注入生成上下文 —— 让模型"读过"全部历史知识，按需加载而非全塞。

存储: engine/data/kb.db（SQLite FTS5，零外部依赖，Windows 兼容）

用法:
  python kb.py build               # 全量构建知识库
  python kb.py query "股票分析"     # 检索测试
  python kb.py inject "写一篇小说"   # 检索并拼成注入块
"""
import json
import os
import re
import sqlite3
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OPENGOD_DIR = os.path.dirname(ROOT)          # skills/opengod
MODULES_DIR = os.path.join(OPENGOD_DIR, "modules")
DATA_DIR = os.path.join(ROOT, "data")
DB_PATH = os.path.join(DATA_DIR, "kb.db")

TOP_K = 3
INJECT_CHARS = 600  # 每个检索块注入的最大字符数


# ---------- 构建 ----------

def _iter_markdown_files():
    for name in sorted(os.listdir(MODULES_DIR)):
        if not name.endswith(".md"):
            continue
        yield name, os.path.join(MODULES_DIR, name)


def _chunk_markdown(text):
    """按 ## 二级标题切块，返回 [(标题, 内容)]"""
    lines = text.splitlines()
    chunks = []
    cur_title = "(头部)"
    cur_body = []
    for ln in lines:
        if re.match(r"^#{1,2}\s+", ln):
            if cur_body and len("".join(cur_body)) > 40:
                chunks.append((cur_title, "\n".join(cur_body)))
            cur_title = re.sub(r"^#{1,2}\s+", "", ln).strip()
            cur_body = []
        else:
            cur_body.append(ln)
    if cur_body and len("".join(cur_body)) > 40:
        chunks.append((cur_title, "\n".join(cur_body)))
    return chunks


def build_kb():
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS kb_chunks")
    cur.execute("DROP TABLE IF EXISTS kb_fts")
    cur.execute("""CREATE TABLE kb_chunks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source TEXT, title TEXT, content TEXT)""")
    cur.execute("""CREATE VIRTUAL TABLE kb_fts USING fts5(
        content, title, source, content='')""")

    total = 0
    for fname, fpath in _iter_markdown_files():
        with open(fpath, encoding="utf-8") as f:
            text = f.read()
        for title, body in _chunk_markdown(text):
            cur.execute("INSERT INTO kb_chunks(source,title,content) VALUES(?,?,?)",
                        (fname, title, body))
            cur.execute("INSERT INTO kb_fts(content,title,source) VALUES(?,?,?)",
                        (body, title, fname))
            total += 1
    conn.commit()
    conn.close()
    print("知识库构建完成: %d 个模块文档 → %d 个知识块" % (len(list(_iter_markdown_files())), total))
    return total


# ---------- 检索 ----------

def _conn():
    os.makedirs(DATA_DIR, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def retrieve(query, top_k=TOP_K):
    if not os.path.exists(DB_PATH):
        return []
    conn = _conn()
    # 查询词清洗：FTS5 特殊字符转义，只保留中英文数字
    q = re.sub(r"[^\w\u4e00-\u9fff ]+", " ", query).strip()
    q = " OR ".join(q.split()[:6]) if q else ""
    rows = []
    if q:
        try:
            rows = conn.execute(
                """SELECT c.source, c.title, c.content,
                          bm25(kb_fts) AS score
                   FROM kb_fts JOIN kb_chunks c ON c.id = kb_fts.rowid
                   WHERE kb_fts MATCH ? ORDER BY score LIMIT ?""",
                (q, top_k)).fetchall()
        except sqlite3.OperationalError:
            rows = []
    conn.close()
    return rows


def inject(query, top_k=TOP_K, max_chars=INJECT_CHARS):
    """检索并把相关块拼成注入上下文（空结果返回空串，不影响主流程）"""
    rows = retrieve(query, top_k)
    if not rows:
        return ""
    parts = ["[知识库检索：任务相关内部经验，供参考]"]
    for source, title, content, _score in rows:
        body = content.strip().replace("\r", "")[:max_chars]
        parts.append("## %s（%s）" % (title, source))
        parts.append(body)
    return "\n\n".join(parts)


# ---------- CLI ----------

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    if cmd == "build":
        build_kb()
    elif cmd == "query":
        q = sys.argv[2]
        for src, title, content, score in retrieve(q):
            print("- [%.3f] %s :: %s\n  %s" % (score, src, title, content[:120]))
    elif cmd == "inject":
        q = sys.argv[2]
        block = inject(q)
        print(block[:1200] if block else "（无检索结果）")
    else:
        print("用法: kb.py build|query|inject")
