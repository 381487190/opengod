# -*- coding: utf-8 -*-
"""OpenGod 智商增强引擎 v12 — L5 评测驱动进化闭环

把基准测试历史（results/*.json）汇聚成"失败模式库"，反哺技能进化数据
（evolution-data/error-patterns.json + routing-rules.json + evolution-log.md）——
让框架"越用越聪明"落到真实数据上。

流程: 扫描结果 → 失败模式聚类 → 按类别算正确率 → 更新路由权重 → 写进化日志

用法:
  python evolve.py                    # 分析全部历史结果并更新进化数据
  python evolve.py --dry-run          # 只看分析，不写盘
"""
import argparse
import datetime
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS_DIR = os.path.join(ROOT, "results")
EVO_DIR = os.path.join(os.path.dirname(ROOT), "evolution-data")  # skills/opengod/evolution-data

CATEGORY_LABELS = {"code": "代码类", "math": "数学逻辑", "fact": "事实知识", "fmt": "文本格式"}
# 失败反馈 → 模式归类
PATTERN_RULES = [
    ("exec_python", "代码运行报错", ["运行报错", "EXEC_ERROR", "执行报错", "SyntaxError", "NameError"]),
    ("exec_python", "代码测试未过", ["测试未通过", "期望", "得到"]),
    ("expression", "表达缺漏", ["缺少关键词", "未匹配模式"]),
    ("format", "格式错误", ["JSON 解析失败", "缺少字段"]),
    ("math", "数值错误", ["期望精确答案"]),
    ("coverage", "覆盖不足", ["要求至少"]),
]


def load_all_results():
    """返回 [{meta, bare, sampling, boosted}] 列表"""
    data = []
    for path in sorted(glob.glob(os.path.join(RESULTS_DIR, "*.json"))):
        try:
            with open(path, encoding="utf-8") as f:
                data.append(json.load(f))
        except Exception:
            continue
    return data


def classify_failure(task_id, feedback):
    fb = (feedback or "").lower()
    for key, label, kws in PATTERN_RULES:
        if any(k.lower() in fb for k in kws):
            return label
    return "其他"


_TASK_INDEX = None


def _load_task_index():
    """从 benchmark.json 建立 id -> (name, category) 映射，供旧结果兜底归类"""
    global _TASK_INDEX
    if _TASK_INDEX is not None:
        return _TASK_INDEX
    idx = {}
    bench_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "benchmark.json")
    try:
        with open(bench_path, encoding="utf-8") as f:
            for t in json.load(f):
                idx[t["id"]] = (t["name"], t["category"])
    except Exception:
        pass
    _TASK_INDEX = idx
    return idx


_TASKS_ORDERED = None


def _load_tasks_ordered():
    """benchmark.json 完整任务列表（顺序），供旧结果按 index 对齐"""
    global _TASKS_ORDERED
    if _TASKS_ORDERED is not None:
        return _TASKS_ORDERED
    bench_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "benchmark.json")
    try:
        with open(bench_path, encoding="utf-8") as f:
            _TASKS_ORDERED = json.load(f)
    except Exception:
        _TASKS_ORDERED = []
    return _TASKS_ORDERED


def analyze(all_data):
    """返回: failures(按任务), cat_acc(按类别), 各模式统计"""
    failures = {}   # task_id -> {task_id, pattern, feedback, modes:set}
    cat_total, cat_pass = {}, {}
    patterns = {}   # pattern -> count
    task_index = _load_task_index()
    ordered = _load_tasks_ordered()

    for item in all_data:
        tasks = item.get("tasks") or ordered
        for mode in ("bare", "sampling", "boosted"):
            res = item.get(mode)
            if not res or not res.get("results"):
                continue
            for i, r in enumerate(res["results"]):
                if i < len(tasks):
                    t = tasks[i]
                    tid, name, cat = t["id"], t["name"], t["category"]
                else:
                    tid = r.get("task_id") or ("task%d" % i)
                    name, cat = task_index.get(tid, ("任务%d" % i, "?"))
                cat_total[cat] = cat_total.get(cat, 0) + 1
                if r["passed"]:
                    cat_pass[cat] = cat_pass.get(cat, 0) + 1
                else:
                    f = failures.setdefault(tid, {"task_id": tid,
                                                  "name": name,
                                                  "category": cat,
                                                  "modes": [],
                                                  "feedbacks": []})
                    f["modes"].append(mode)
                    f["feedbacks"].append(r.get("feedback", ""))
    # 模式统计
    for f in failures.values():
        fb = " ".join(f["feedbacks"])
        p = classify_failure(f["task_id"], fb)
        f["pattern"] = p
        patterns[p] = patterns.get(p, 0) + 1
    cat_acc = {k: round(v / cat_total[k] * 100, 1) for k, v in cat_pass.items()
               if cat_total.get(k)}
    return failures, cat_acc, patterns


def update_evolution_data(failures, cat_acc, patterns, all_data, dry=False):
    os.makedirs(EVO_DIR, exist_ok=True)
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 1. error-patterns.json（兼容旧占位 []）
    ep_path = os.path.join(EVO_DIR, "error-patterns.json")
    ep = {}
    if os.path.exists(ep_path):
        with open(ep_path, encoding="utf-8") as f:
            old = json.load(f)
            if isinstance(old, dict):
                ep = old
    ep.setdefault("updated", now)
    ep["updated"] = now
    ep.setdefault("history", []).append({
        "time": now,
        "runs": len(all_data),
        "patterns": patterns,
    })
    ep["latest_failures"] = [
        {"task": f["name"], "category": f["category"], "pattern": f["pattern"],
         "modes": sorted(set(f["modes"])), "feedback": (f["feedbacks"] or [""])[0][:120]}
        for f in sorted(failures.values(), key=lambda x: -x["modes"].count("boosted"))
    ]
    if not dry:
        with open(ep_path, "w", encoding="utf-8") as f:
            json.dump(ep, f, ensure_ascii=False, indent=2)

    # 2. routing-rules.json —— 类别正确率 → 模块权重倾向（兼容旧占位 []）
    rr_path = os.path.join(EVO_DIR, "routing-rules.json")
    rr = {}
    if os.path.exists(rr_path):
        with open(rr_path, encoding="utf-8") as f:
            old = json.load(f)
            if isinstance(old, dict):
                rr = old
    rr.setdefault("updated", now)
    rr["updated"] = now
    rr["category_accuracy"] = {CATEGORY_LABELS.get(k, k): v for k, v in cat_acc.items()}
    rr["module_weight_hints"] = {
        CATEGORY_LABELS.get("math", "数学逻辑"): "math 类裸跑正确率 %.1f%% → 命中数学任务建议直接走增强链路（验证-重试）" % cat_acc.get("math", 0),
        CATEGORY_LABELS.get("fmt", "文本格式"): "fmt 类裸跑正确率 %.1f%% → 枚举/格式任务建议提示'完整输出所有要点'" % cat_acc.get("fmt", 0),
    }
    if not dry:
        with open(rr_path, "w", encoding="utf-8") as f:
            json.dump(rr, f, ensure_ascii=False, indent=2)

    # 3. evolution-log.md
    log_path = os.path.join(EVO_DIR, "evolution-log.md")
    lines = ["## %s 进化记录（L5 评测闭环）" % now]
    lines.append("- 基准轮次: %d 份结果" % len(all_data))
    lines.append("- 类别正确率: %s" % ", ".join("%s %.1f%%" % (CATEGORY_LABELS.get(k, k), v)
                                                 for k, v in sorted(cat_acc.items())))
    lines.append("- 失败模式: %s" % ", ".join("%s×%d" % (k, v) for k, v in
                                             sorted(patterns.items(), key=lambda x: -x[1])))
    if not dry:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    return ep_path, rr_path, log_path


def main():
    ap = argparse.ArgumentParser(description="L5 评测驱动进化闭环")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    all_data = load_all_results()
    if not all_data:
        print("results/ 下没有评测数据，先跑 run_benchmark.py")
        return
    failures, cat_acc, patterns = analyze(all_data)
    print("分析 %d 份基准结果:" % len(all_data))
    print("- 类别正确率: %s" % ", ".join("%s %.1f%%" % (CATEGORY_LABELS.get(k, k), v)
                                         for k, v in sorted(cat_acc.items())))
    print("- 失败任务: %d 个" % len(failures))
    print("- 失败模式: %s" % ", ".join("%s×%d" % (k, v) for k, v in
                                     sorted(patterns.items(), key=lambda x: -x[1])))
    paths = update_evolution_data(failures, cat_acc, patterns, all_data, args.dry_run)
    if args.dry_run:
        print("(dry-run，未写盘)")
    else:
        print("已更新: %s" % " / ".join(paths))


if __name__ == "__main__":
    main()
