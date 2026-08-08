# -*- coding: utf-8 -*-
"""OpenGod 智商增强引擎 v12 — 基准测试运行器（三模式对比）

对照实验：同一批任务跑三种模式，用客观验证器评分：
  bare      — 裸模型：单次生成，无任何增强（基线）
  sampling  — L1 采样层：Best-of-N 多路生成，验证器选最优（无反馈重试）
  boosted   — L2 验证层：生成→外部验证→反馈重试（最多 N 次）

用法:
  python run_benchmark.py --mode all             # 三模式全跑（默认推荐）
  python run_benchmark.py --mode both            # 裸跑+增强跑
  python run_benchmark.py --mode sampling        # 只跑采样层
  python run_benchmark.py --mode all --limit 8   # 冒烟
  python run_benchmark.py --sampling 5           # 采样候选数 N
"""
import argparse
import datetime
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import llm as llm_mod
import sampler as sampler_mod
import verifier as ver_mod

CONFIG = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
BENCH_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "benchmark.json")
RESULTS_DIR = os.path.join(ROOT, "results")


def run_bare(task, sys_prompt, model, temperature):
    t0 = time.time()
    answer = llm_mod.generate(task["prompt"], system=sys_prompt, model=model,
                              temperature=temperature)
    v = ver_mod.verify(task, answer)
    return {
        "passed": v.passed, "score": round(v.score, 2), "answer": answer,
        "feedback": v.feedback, "attempts": 1,
        "seconds": round(time.time() - t0, 1),
    }


def run_boosted(task, sys_prompt, model, temperature, max_retries):
    prompt = task["prompt"]
    t0 = time.time()
    last_v = None
    last_answer = ""
    for attempt in range(1, max_retries + 1):
        last_answer = llm_mod.generate(prompt, system=sys_prompt, model=model,
                                       temperature=temperature)
        v = ver_mod.verify(task, last_answer)
        last_v = v
        if v.passed:
            return {
                "passed": True, "score": round(v.score, 2), "answer": last_answer,
                "feedback": "", "attempts": attempt,
                "seconds": round(time.time() - t0, 1),
            }
        prompt = (task["prompt"]
                  + "\n\n[第%d次生成未通过外部验证]\n验证器反馈：%s\n"
                    "请根据反馈修正你的答案后重新完整输出。"
                  % (attempt, (v.feedback or "")[:400]))
    return {
        "passed": False, "score": round(last_v.score, 2), "answer": last_answer,
        "feedback": last_v.feedback, "attempts": max_retries,
        "seconds": round(time.time() - t0, 1),
    }


def load_benchmark():
    return json.load(open(BENCH_FILE, encoding="utf-8"))


def summarize(results, tasks):
    by_cat = {}
    total = {"n": 0, "pass": 0, "attempts": 0}
    for r, t in zip(results, tasks):
        total["n"] += 1
        total["pass"] += 1 if r["passed"] else 0
        total["attempts"] += r["attempts"]
        c = by_cat.setdefault(t["category"], {"n": 0, "pass": 0})
        c["n"] += 1
        c["pass"] += 1 if r["passed"] else 0
    total_acc = round(total["pass"] / total["n"] * 100, 1) if total["n"] else 0
    cat_acc = {k: round(v["pass"] / v["n"] * 100, 1) for k, v in by_cat.items()}
    return total, total_acc, cat_acc


def render_report(meta, bare_res, samp_res, boost_res, tasks):
    lines = []
    lines.append("# OpenGod 智商增强引擎 — 基准测试报告（三模式对比）\n")
    lines.append("> 生成时间：%s ｜ 模型：%s ｜ 任务数：%d ｜ 采样 N=%d ｜ 最大重试：%d\n"
                 % (meta["time"], meta["model"], meta["n"],
                    meta["sampling"], meta["max_retries"]))
    lines.append("\n## 一、结果总览\n")
    lines.append("| 指标 | 裸跑 | 采样(Best-of-N) | 增强(验证-重试) | 采样提升 | 增强提升 |")
    lines.append("|------|:--:|:--:|:--:|:--:|:--:|")
    cats = ["code", "math", "fact", "fmt"]
    labels = {"code": "代码类", "math": "数学逻辑", "fact": "事实知识", "fmt": "文本格式"}
    for cat in cats:
        b = (bare_res or {}).get("cat_acc", {}).get(cat, 0)
        s = (samp_res or {}).get("cat_acc", {}).get(cat, 0)
        e = (boost_res or {}).get("cat_acc", {}).get(cat, 0)
        s_d = ("%+.1f 点" % (s - b)) if samp_res else "-"
        e_d = ("%+.1f 点" % (e - b)) if boost_res else "-"
        lines.append("| %s | %.1f%% | %.1f%% | %.1f%% | %s | %s |"
                     % (labels[cat], b, s, e, s_d, e_d))
    b_all = (bare_res or {}).get("acc", 0)
    s_all = (samp_res or {}).get("acc", 0)
    e_all = (boost_res or {}).get("acc", 0)
    s_d = ("%+.1f 点" % (s_all - b_all)) if samp_res else "-"
    e_d = ("%+.1f 点" % (e_all - b_all)) if boost_res else "-"
    lines.append("| **总分** | **%.1f%%** | **%.1f%%** | **%.1f%%** | **%s** | **%s** |"
                 % (b_all, s_all, e_all, s_d, e_d))
    lines.append("\n## 二、任务明细\n")
    lines.append("| 任务 | 裸跑 | 采样 | 增强 | 增强尝试 |")
    lines.append("|------|:--:|:--:|:--:|:--:|")
    for i, t in enumerate(tasks):
        b = (bare_res or {}).get("results", [])
        s = (samp_res or {}).get("results", [])
        e = (boost_res or {}).get("results", [])
        b_mark = "PASS" if i < len(b) and b[i]["passed"] else "FAIL"
        s_mark = "PASS" if i < len(s) and s[i]["passed"] else "FAIL"
        e_mark = "PASS" if i < len(e) and e[i]["passed"] else "FAIL"
        e_att = str(e[i]["attempts"]) if i < len(e) else "-"
        lines.append("| %s | %s | %s | %s | %s |" % (t["name"], b_mark, s_mark, e_mark, e_att))
    # 失败案例
    lines.append("\n## 三、失败案例分析（验证器反馈）\n")
    shown = 0
    for name, res in [("裸跑", bare_res), ("采样", samp_res), ("增强", boost_res)]:
        if not res:
            continue
        for r_s, t in zip(res["results"], tasks):
            if not r_s["passed"] and r_s.get("feedback"):
                lines.append("- **[%s] %s**：%s\n" % (name, t["name"], r_s["feedback"][:160]))
                shown += 1
                if shown >= 10:
                    break
        if shown >= 10:
            break
    if shown == 0:
        lines.append("（无失败案例）\n")
    lines.append("\n## 四、结论\n")
    notes = []
    if samp_res and boost_res:
        d1 = s_all - b_all
        d2 = e_all - b_all
        if d1 > 0:
            notes.append("采样层（Best-of-N）提升 **%+.1f 点**——多路生成+验证器选优有效。" % d1)
        if d2 > 0:
            notes.append("增强层（验证-重试）提升 **%+.1f 点**——反馈闭环进一步封顶。" % d2)
        if d2 > d1:
            notes.append("验证-重试比纯采样提升更多（%+.1f vs %+.1f），因为反馈携带了错误定位信息。" % (d2, d1))
        if d1 >= d2 and d1 > 0:
            notes.append("采样层与增强层接近——对验证器强任务，纯采样已接近上限。")
    elif samp_res:
        notes.append("采样层提升 **%+.1f 点**。" % (s_all - b_all))
    elif boost_res:
        notes.append("增强层提升 **%+.1f 点**。" % (e_all - b_all))
    lines.append("".join("- %s\n" % n for n in notes))
    return "".join(lines)


def main():
    ap = argparse.ArgumentParser(description="OpenGod 智商增强基准测试（三模式）")
    ap.add_argument("--mode", choices=["both", "bare", "boosted", "sampling", "all"],
                    default="all")
    ap.add_argument("--model", default=None)
    ap.add_argument("--limit", type=int, default=0, help="只跑前 N 个任务（冒烟测试）")
    ap.add_argument("--sampling", type=int, default=3, help="采样层候选数 N（默认 3）")
    ap.add_argument("--sampling-temp", type=float, default=0.7, help="采样温度")
    ap.add_argument("--diverse", action="store_true",
                    help="采样层启用多样性（多角度提示+温度梯度 0.7/1.0/1.2）")
    ap.add_argument("--ids", default=None, help="只跑指定任务ID（逗号分隔，如 9,20,8）")
    ap.add_argument("--out", default=None, help="输出报告文件名前缀")
    args = ap.parse_args()

    tasks = load_benchmark()
    if args.ids:
        ids = {x.strip() for x in args.ids.split(",")}
        tasks = [t for t in tasks if t["id"] in ids]
    if args.limit > 0:
        tasks = tasks[:args.limit]
    model = args.model or CONFIG["llm"]["models"][0]
    sys_prompt = CONFIG["benchmark"]["system_prompt"]
    temperature = CONFIG["benchmark"]["temperature"]
    max_retries = CONFIG["benchmark"]["max_retries"]

    os.makedirs(RESULTS_DIR, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    print("任务数: %d ｜ 模型: %s ｜ 模式: %s ｜ 采样 N=%d\n"
          % (len(tasks), model, args.mode, args.sampling))

    bare_res = {"results": [], "acc": 0.0, "cat_acc": {}}
    samp_res = {"results": [], "acc": 0.0, "cat_acc": {}}
    boost_res = {"results": [], "acc": 0.0, "cat_acc": {}}

    if args.mode in ("both", "all", "bare"):
        print("== 裸跑（单次生成，无增强）==")
        for i, t in enumerate(tasks, 1):
            r = run_bare(t, sys_prompt, model, temperature)
            bare_res["results"].append(r)
            print("[%02d/%02d] %-18s %s (%.1fs)"
                  % (i, len(tasks), t["name"], "PASS" if r["passed"] else "FAIL", r["seconds"]))
            if not r["passed"] and r["feedback"]:
                print("        反馈: %s" % r["feedback"][:120])
        total, acc, cat = summarize(bare_res["results"], tasks)
        bare_res["acc"], bare_res["cat_acc"] = acc, cat
        print("\n裸跑总分: %.1f%%\n" % acc)

    if args.mode in ("sampling", "all"):
        div_note = "多样性" if args.diverse else "同质"
        print("== 采样跑（Best-of-N, N=%d, %s, 无反馈重试）=="
              % (args.sampling, div_note))
        for i, t in enumerate(tasks, 1):
            r = sampler_mod.best_of_n(t, sys_prompt, model, n=args.sampling,
                                      temperature=args.sampling_temp,
                                      diverse=args.diverse)
            samp_res["results"].append(r)
            print("[%02d/%02d] %-18s %s (N=%d, %.1fs)"
                  % (i, len(tasks), t["name"], "PASS" if r["passed"] else "FAIL",
                     r["candidates"], r["seconds"]))
            if not r["passed"] and r["feedback"]:
                print("        反馈: %s" % r["feedback"][:120])
        total, acc, cat = summarize(samp_res["results"], tasks)
        samp_res["acc"], samp_res["cat_acc"] = acc, cat
        print("\n采样跑总分: %.1f%%\n" % acc)

    if args.mode in ("both", "all", "boosted"):
        print("== 增强跑（生成→外部验证→重试 ≤%d）==" % max_retries)
        for i, t in enumerate(tasks, 1):
            r = run_boosted(t, sys_prompt, model, temperature, max_retries)
            boost_res["results"].append(r)
            print("[%02d/%02d] %-18s %s (%d 次尝试, %.1fs)"
                  % (i, len(tasks), t["name"], "PASS" if r["passed"] else "FAIL",
                     r["attempts"], r["seconds"]))
            if not r["passed"] and r["feedback"]:
                print("        反馈: %s" % r["feedback"][:120])
        total, acc, cat = summarize(boost_res["results"], tasks)
        boost_res["acc"], boost_res["cat_acc"] = acc, cat
        print("\n增强跑总分: %.1f%%" % acc)

    has_bare = bool(bare_res["results"])
    if args.mode == "all":
        print("\n采样提升: %+.1f 点 ｜ 增强提升: %+.1f 点"
              % (samp_res["acc"] - bare_res["acc"], boost_res["acc"] - bare_res["acc"]))
    elif args.mode == "both":
        print("\n增强提升: %+.1f 点" % (boost_res["acc"] - bare_res["acc"]))

    # 输出
    prefix = args.out or ("benchmark_%s" % ts)
    json_path = os.path.join(RESULTS_DIR, prefix + ".json")
    payload = {
        "meta": {"time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                 "model": model, "n": len(tasks), "max_retries": max_retries,
                 "mode": args.mode, "sampling": args.sampling},
        "tasks": [{"id": t["id"], "name": t["name"], "category": t["category"]}
                  for t in tasks],
        "bare": None if not bare_res["results"] else {"acc": bare_res["acc"],
                "cat_acc": bare_res["cat_acc"], "results": bare_res["results"]},
        "sampling": None if not samp_res["results"] else {"acc": samp_res["acc"],
                "cat_acc": samp_res["cat_acc"], "results": samp_res["results"]},
        "boosted": None if not boost_res["results"] else {"acc": boost_res["acc"],
                "cat_acc": boost_res["cat_acc"], "results": boost_res["results"]},
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    if has_bare:
        meta = payload["meta"]
        md = render_report(meta, bare_res, samp_res, boost_res, tasks)
        md_path = os.path.join(RESULTS_DIR, prefix + ".md")
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(md)
        print("\n报告: %s" % md_path)
    print("数据: %s" % json_path)


if __name__ == "__main__":
    main()
