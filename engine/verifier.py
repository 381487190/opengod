# -*- coding: utf-8 -*-
"""OpenGod 智商增强引擎 v12 — L2 验证层（外部验证器）

核心思想：智商增强的最大杠杆 = 让"客观验证"取代"模型自评"。
模型自己检查自己（自检清单）不可靠；这里用外部规则/代码执行做客观校验。

支持 6 种验证方式：
  exec_python  — 沙箱执行代码 + 测试用例断言（最强验证，代码任务用）
  exact        — 精确匹配（去空白、忽略大小写）
  contains     — 关键词命中（支持分组：groups 中每组至少命中一个）
  json_valid   — JSON 可解析 + 必含字段
  regex        — 正则匹配（全部 pattern 命中才算过）
  count        — 数量 + 关键词双重检查（列举类任务用）

纯标准库实现。
"""
import ast
import json
import re
import subprocess
import sys

DEFAULT_PYTHON = sys.executable


class Verdict:
    """验证结果：passed 是否通过；score 0-1；feedback 失败原因（喂回给模型修正）"""

    def __init__(self, passed, score=0.0, feedback=""):
        self.passed = passed
        self.score = score
        self.feedback = feedback

    def __repr__(self):
        return "<Verdict passed=%s score=%.2f>" % (self.passed, self.score)


def verify(task, answer, python=None, timeout=10):
    """对任务答案执行外部验证。task 需含 verify_type 与对应参数。"""
    vtype = task.get("verify_type", "")
    handler = {
        "exec_python": lambda: _verify_exec_python(task, answer, python, timeout),
        "exact": lambda: _verify_exact(task, answer),
        "contains": lambda: _verify_contains(task, answer),
        "json_valid": lambda: _verify_json(task, answer),
        "regex": lambda: _verify_regex(task, answer),
        "count": lambda: _verify_count(task, answer),
    }.get(vtype)
    if handler is None:
        return Verdict(False, 0.0, "未知验证类型: %s" % vtype)
    return handler()


def extract_code(answer):
    """从回答中提取代码块（优先 ``` 围栏，否则整段）"""
    m = re.search(r"```(?:python)?\s*\n(.*?)```", answer, re.S)
    if m:
        return m.group(1).strip()
    return answer.strip()


def _eq(r, e):
    """比较结果：tuple/list 视作相等，其余按值比较"""
    if isinstance(r, (list, tuple)) and isinstance(e, (list, tuple)):
        return list(r) == list(e)
    return r == e


# ---------- 验证器实现 ----------

def _verify_exec_python(task, answer, python=None, timeout=10):
    """沙箱执行：把用户代码 + 测试用例拼成脚本，subprocess 跑真实 Python"""
    code = extract_code(answer)
    if not code:
        return Verdict(False, 0.0, "未提取到代码")
    tests = task.get("tests", [])
    py = python or DEFAULT_PYTHON

    script = []
    script.append("user_code = %r" % code)
    script.append("ns = {}")
    script.append("try:")
    script.append("    exec(compile(user_code, '<user_code>', 'exec'), ns)")
    script.append("except Exception as e:")
    script.append("    print('EXEC_ERROR: ' + repr(e))")
    script.append("    raise SystemExit")
    script.append("failures = []")
    for t in tests:
        expr = t.get("input", "")
        expect = t.get("expect")
        script.append("try:")
        script.append("    r = eval(%r, ns)" % expr)
        script.append("    if not _eq(r, %r):" % expect)
        script.append("        failures.append('  ' + %r + ' => 期望 ' + repr(%r) + ' 得到 ' + repr(r))" % (expr, expect))
        script.append("except Exception as e:")
        script.append("    failures.append('  ' + %r + ' 执行报错: ' + repr(e))" % expr)
    script.append("total = %d" % len(tests))
    script.append("passed = total - len(failures)")
    script.append("if failures:")
    script.append("    print('FEEDBACK:')")
    script.append("    for f in failures: print(f)")
    script.append("print('RESULT: %d/%d' % (passed, total))")

    # _eq 注入
    script.insert(0, "def _eq(r, e):\n    if isinstance(r, (list, tuple)) and isinstance(e, (list, tuple)):\n        return list(r) == list(e)\n    return r == e\n")

    full = "\n".join(script)
    try:
        proc = subprocess.run(
            [py, "-c", full],
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=sys._MEIPASS if hasattr(sys, "_MEIPASS") else None,
        )
    except subprocess.TimeoutExpired:
        return Verdict(False, 0.0, "代码执行超时（>%ds），可能有死循环" % timeout)
    except Exception as e:
        return Verdict(False, 0.0, "沙箱启动失败: %s" % e)

    out = (proc.stdout or "") + (proc.stderr or "")
    if "EXEC_ERROR" in out:
        line = [l for l in out.splitlines() if "EXEC_ERROR" in l]
        return Verdict(False, 0.0, "代码运行报错: " + (line[0] if line else "unknown"))

    m = re.search(r"RESULT: (\d+)/(\d+)", out)
    if not m:
        return Verdict(False, 0.0, "无法解析执行结果: " + out[:300])
    passed_n, total_n = int(m.group(1)), int(m.group(2))
    if total_n == 0:
        return Verdict(False, 0.0, "没有测试用例")
    if passed_n == total_n:
        return Verdict(True, 1.0, "全部 %d 个测试用例通过" % total_n)
    fb = re.search(r"FEEDBACK:\n(.*?)(?:\nRESULT:|\Z)", out, re.S)
    feedback = fb.group(1).strip() if fb else ""
    return Verdict(False, passed_n / total_n, "测试未通过 %d/%d：\n%s" % (passed_n, total_n, feedback))


def _verify_exact(task, answer):
    expect = str(task.get("answer", "")).strip()
    got = re.sub(r"\s+", " ", str(answer)).strip()
    ok = _norm_exact(got) == _norm_exact(expect)
    return Verdict(ok, 1.0 if ok else 0.0,
                   "" if ok else "期望精确答案 %r，得到 %r" % (expect, got[:100]))


def _norm_exact(s):
    return re.sub(r"[\s,，。；;：:（）()]", "", s).lower()


def _verify_contains(task, answer):
    """groups: [[k1,k2],[k3]] 每组至少命中一个；未命中组返回提示"""
    groups = task.get("groups") or [[k] for k in (task.get("keywords") or [])]
    text = str(answer).lower()
    missing = []
    for g in groups:
        if not any(k.lower() in text for k in g):
            missing.append("/".join(g))
    ok = not missing
    return Verdict(ok, 1.0 if ok else 0.0,
                   "" if ok else "缺少关键词: %s" % "、".join(missing))


def _verify_json(task, answer):
    m = re.search(r"\{.*\}", answer, re.S)
    if not m:
        return Verdict(False, 0.0, "未找到 JSON 对象")
    try:
        obj = json.loads(m.group(0))
    except Exception as e:
        return Verdict(False, 0.0, "JSON 解析失败: %s" % e)
    if not isinstance(obj, dict):
        return Verdict(False, 0.0, "JSON 顶层不是对象")
    missing = [f for f in (task.get("fields") or []) if f not in obj]
    ok = not missing
    return Verdict(ok, 1.0 if ok else 0.0,
                   "" if ok else "缺少字段: %s" % "、".join(missing))


def _verify_regex(task, answer):
    patterns = task.get("patterns") or []
    missing = [p for p in patterns if not re.search(p, answer, re.S | re.I)]
    ok = not missing
    return Verdict(ok, 1.0 if ok else 0.0,
                   "" if ok else "未匹配模式: %s" % "、".join(missing))


def _verify_count(task, answer):
    """要求至少 min 条，且每条/整体命中 min_keywords 个关键词"""
    text = str(answer)
    min_items = task.get("min", 3)
    keywords = task.get("keywords") or []
    min_kw = task.get("min_keywords", 1)

    # 按换行/编号切分条目
    items = [l for l in re.split(r"[\n]+", text) if l.strip()]
    if len(items) < min_items:
        return Verdict(False, 0.0, "只列出 %d 条，要求至少 %d 条" % (len(items), min_items))
    hits = sum(1 for k in keywords if k in text)
    ok = hits >= min_kw
    return Verdict(ok, 1.0 if ok else 0.0,
                   "" if ok else "命中关键词 %d 个，要求至少 %d 个（%s）"
                   % (hits, min_kw, "、".join(keywords)))


if __name__ == "__main__":
    # 自检
    t = {"verify_type": "exact", "answer": "450"}
    print(verify(t, "450"))
    t3 = {"verify_type": "contains", "groups": [["上下文", "资源"], ["异常"]]}
    print(verify(t3, "with 语句用于上下文管理，自动处理资源释放和异常"))
    t2 = {"verify_type": "exec_python",
          "tests": [{"input": "is_prime(97)", "expect": True},
                    {"input": "is_prime(91)", "expect": False}]}
    print(verify(t2, "def is_prime(n):\n    for i in range(2, n):\n        if n % i == 0:\n            return False\n    return True"))
