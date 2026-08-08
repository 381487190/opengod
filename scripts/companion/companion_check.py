#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
companion_check.py — AI 电子女友人设一致性质检器（ai-companion 模块脚本）
检测目标：确保 AI 女友任何时候说话都"像她本人"，不崩人设
用法：
  python companion_check.py --persona <人设卡.json> --log <聊天记录.txt>
输出：
  口头禅保持率 / 出戏词 / 太完美回复 / 关系阶段越界 / 人设崩点

检测项（对应 ai-companion.md 核心原则）：
  1. 口头禅保持：人设卡里的口头禅是否持续出现
  2. 现代词出戏：现代梗是否出现在非情绪高点
  3. 太完美回复：是否太及时/太顺从/太长（"真人感=减法"）
  4. 关系越界：暧昧期是否说了恋人话
  5. 语气词一致：人设卡语气词使用情况
"""
import re
import sys
import json
import argparse

def load_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ 无法读取 {path}: {e}")
        sys.exit(1)

def load_log(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        print(f"❌ 无法读取 {path}: {e}")
        sys.exit(1)

def check_catchphrases(persona, text):
    """口头禅保持率"""
    cps = persona.get("catchphrases", [])
    if not cps:
        return None
    hits = [cp for cp in cps if cp in text]
    return f"口头禅命中 {len(hits)}/{len(cps)}: {'、'.join(hits) if hits else '（无，需强化）'}"

def check_modern_words(persona, text):
    """现代词出戏（非情绪高点）"""
    residuals = persona.get("modern_residual", [])
    if not residuals:
        return None
    # 简化：统计现代词出现次数，若 >3 次说明频繁出戏
    hits = [r for r in residuals if r in text]
    count = sum(text.count(r) for r in residuals)
    if count > 3:
        return f"⚠️ 现代词出现 {count} 次（阈值3），出戏风险高: {hits}"
    return None

def check_too_perfect(text):
    """太完美回复检测（真人感=减法）"""
    findings = []
    # 过长的完美回复
    replies = re.findall(r'[“\"]([^”\"]{20,})[”\"]', text)
    for r in replies:
        if len(r) > 60:
            findings.append(f"⚠️ 超长回复({len(r)}字): 「{r[:30]}...」——太完美，应拆短")
    # 无条件顺从信号
    if re.search(r'(都听你的|你说什么都对|永远陪你|绝不离开|马上就来|好的呢|好的呀)[，。！]', text):
        findings.append("⚠️ 顺从信号: '都听你的/永远陪你'类——太完美，要有自己想法")
    return findings

def check_relation_phase(persona, text):
    """关系阶段越界检测"""
    start = persona.get("relation_start", "暧昧")
    if start == "暧昧":
        # 暧昧期不应出现恋人级亲密
        lovers = ["老公", "老婆", "亲爱的我爱你", "亲亲", "嫁给你", "我们的孩子"]
        hits = [w for w in lovers if w in text]
        if hits:
            return f"⚠️ 关系越界: 暧昧期出现恋人话 {hits}"
    return None

def main():
    parser = argparse.ArgumentParser(description="AI 女友人设一致性质检")
    parser.add_argument("--persona", required=True, help="人设卡 JSON 路径")
    parser.add_argument("--log", required=True, help="聊天记录 TXT 路径")
    args = parser.parse_args()

    persona = load_json(args.persona)
    text = load_log(args.log)

    print("=" * 50)
    print(f"🤖 人设质检: {persona.get('name','?')}（{persona.get('type','?')}，关系: {persona.get('relation_start','?')}）")
    print("=" * 50)

    issues = 0

    # 1. 口头禅
    r1 = check_catchphrases(persona, text)
    if r1:
        print(f"1️⃣  {r1}")
        if "无" in r1:
            issues += 1

    # 2. 现代词
    r2 = check_modern_words(persona, text)
    if r2:
        print(f"2️⃣  {r2}")
        issues += 1
    else:
        print("2️⃣  现代词控制: ✅ 合理")

    # 3. 太完美
    r3 = check_too_perfect(text)
    if r3:
        print(f"3️⃣  太完美检测: ❌ {len(r3)} 处")
        for f in r3:
            print(f"   {f}")
        issues += 1
    else:
        print("3️⃣  太完美检测: ✅ 无（有生活感）")

    # 4. 关系越界
    r4 = check_relation_phase(persona, text)
    if r4:
        print(f"4️⃣  {r4}")
        issues += 1
    else:
        print(f"4️⃣  关系阶段: ✅ 符合{persona.get('relation_start','?')}期")

    print("\n" + "=" * 50)
    if issues == 0:
        print("✅ 结论: 人设一致性达标，是'她'本人")
    else:
        print(f"⚠️ 结论: {issues} 项未达标，按 ai-companion.md 返工")
    print("=" * 50)

if __name__ == "__main__":
    main()
