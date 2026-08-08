# -*- coding: utf-8 -*-
"""OpenGod 智商增强引擎 v12 — L1 采样层（Self-Consistency / Best-of-N）

核心思想：单次生成存在随机性（采样噪声）；同一问题多路采样 N 个候选，
用外部验证器（或投票）选出最优答案 —— 不改变模型，只改变"采样预算"。

两种策略：
  best_of_n         — 每个候选跑外部验证器，取"通过且得分最高"者（有验证器的任务）
  self_consistency  — 多候选提取答案后多数投票（无验证器 / 纯生成任务）

对应论文依据：Self-Consistency（GSM8K 18%→33%）；Best-of-N 是验证器场景的采样上界。
"""
import time

import llm as llm_mod
import verifier as ver_mod


DIVERSITY_HINTS = [
    "",  # 原题
    "\n提示：请换一种思路或方法解答这个问题，注意保持输出格式完整。",
    "\n提示：请以最严谨规范的方式作答，确保包含所有必要的数值、单位、比例或细节。",
]

DIVERSITY_TEMPS = [0.7, 1.0, 1.2]


def best_of_n(task, sys_prompt, model, n=3, temperature=0.7,
              max_tokens=3000, base_url=None, diverse=False):
    """生成 N 个候选 → 外部验证器逐个体检 → 返回最优。

    diverse=True 时：每个候选用不同的"多角度提示"+ 温度梯度（0.7/1.0/1.2），
    增加候选多样性（解决同质候选导致 Best-of-N 失效的问题）。

    结果 dict 与 run_benchmark 的 bare/boosted 同构（passed/score/attempts/...）。
    """
    t0 = time.time()
    candidates = []
    for i in range(n):
        prompt = task["prompt"]
        t = temperature
        if diverse:
            hint = DIVERSITY_HINTS[i % len(DIVERSITY_HINTS)]
            if hint:
                prompt = prompt + hint
            t = DIVERSITY_TEMPS[i % len(DIVERSITY_TEMPS)]
        ans = llm_mod.generate(prompt, system=sys_prompt, model=model,
                               temperature=t, max_tokens=max_tokens,
                               base_url=base_url)
        v = ver_mod.verify(task, ans)
        candidates.append((v.passed, v.score, ans, v))

    # 选优规则：passed 优先 > 分数 > 顺序
    best = max(candidates, key=lambda c: (c[0], c[1]))
    passed, score, answer, v = best
    return {
        "passed": passed,
        "score": round(score, 2),
        "answer": answer,
        "feedback": "" if passed else (v.feedback or "所有 %d 个候选均未通过" % n),
        "attempts": 1,
        "seconds": round(time.time() - t0, 1),
        "candidates": n,
    }


def self_consistency(task, sys_prompt, model, n=5, temperature=0.7,
                     max_tokens=3000, base_url=None):
    """Self-Consistency：多候选 + 答案聚类投票。

    对 exact/contains 类任务：每个候选先过验证器取分数，按"答案文本"聚类，
    出现最多的簇优先；同簇内取最高分。等价于 best_of_n 的投票增强版，
    适合无严格标准答案但答案可归一的任务。
    """
    t0 = time.time()
    clusters = {}
    for _ in range(n):
        ans = llm_mod.generate(task["prompt"], system=sys_prompt, model=model,
                               temperature=temperature, max_tokens=max_tokens,
                               base_url=base_url)
        v = ver_mod.verify(task, ans)
        key = _normalize(ans)
        cl = clusters.setdefault(key, {"count": 0, "best_score": -1.0,
                                       "passed": False, "answer": ans,
                                       "feedback": v.feedback, "score": v.score})
        cl["count"] += 1
        if v.passed:
            cl["passed"] = True
        if v.score > cl["best_score"]:
            cl["best_score"] = v.score
            cl["answer"] = ans
            cl["feedback"] = v.feedback
            cl["score"] = v.score

    # 选优：通过的簇 > 票数 > 分数
    best_cl = max(clusters.values(),
                  key=lambda c: (c["passed"], c["count"], c["best_score"]))
    return {
        "passed": best_cl["passed"],
        "score": round(best_cl["score"], 2),
        "answer": best_cl["answer"],
        "feedback": "" if best_cl["passed"] else (best_cl["feedback"] or "无候选通过"),
        "attempts": 1,
        "seconds": round(time.time() - t0, 1),
        "candidates": n,
    }


def _normalize(text):
    """答案聚类键：压缩空白、去符号、小写，截断"""
    s = "".join(ch for ch in str(text) if ch.isalnum())
    return s[:120].lower()


if __name__ == "__main__":
    # 自检：本地验证 best_of_n 结构
    t = {"verify_type": "exact", "answer": "450"}
    r = best_of_n(t, "你是助手", "agnes-2.5-flash", n=1, temperature=0.2)
    print(r["passed"], r["score"], r["candidates"])
