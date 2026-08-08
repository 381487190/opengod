#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
dialogue_check.py — 对话真实性质检脚本（novel-writing 真集成第 10 个脚本）
检测目标：解决"AI 对话像念稿"问题
用法：
  python dialogue_check.py --file <正文.md> [--dialog-ratio 30]
输出：对话占比 / 平均对话字数 / AI味对话句列表 / 建议

检测项（对应 dialogue_realism.md）：
  1. 对话占比（应 ≥30%，默认阈值可调）
  2. 平均对话字数（应 ≤20 字，超长=念稿）
  3. 书面语对话检测（"母亲，我甚是想念您"式 → 标红）
  4. 升华宣言检测（"从今天起/我一定能/让他们高攀不起"式 → 标红）
  5. 标准动作标签检测（攥拳/咬唇/眼眶一热/深吸一口气 高频 → 提示）
"""
import re
import sys
import argparse

# AI 味信号库
AI_PATTERNS = {
    "升华宣言": r"(从今天起|从这一刻起|我一定会|我一定能|让那些|高攀不起|活出个人样|记住这一天|路还长|来日方长)",
    "书面语对话": r"(母亲，|甚是想念|岂能|尔等|本宫|妾身|还望|承蒙|万望|在下告辞)",
    "标准情绪标签": r"(攥紧拳头|咬紧嘴唇|眼眶一热|深吸一口气|心跳加速|浑身颤抖|指甲陷进掌心)",
    "AI连接词": r"(然而|与此同时|毋庸置疑|不禁让人|值得一提|不难发现)",
    "说教独白": r"(我们要学会|人这一生|正所谓|一定要记住|所以说啊)",
}

def extract_dialogue(text):
    """提取所有引号内对话"""
    # 支持中文引号和英文引号
    dialogs = re.findall(r'[“\"]([^”\"]+)[”\"]', text)
    return dialogs

def extract_paragraphs(text):
    """按段落统计（用于计算对话占比）"""
    paras = [p.strip() for p in text.split('\n') if p.strip() and not p.strip().startswith('#')]
    return paras

def check_dialog_ratio(text):
    """计算对话占比：对话段 / 总段数"""
    paras = extract_paragraphs(text)
    if not paras:
        return 0, 0
    dialog_paras = 0
    for p in paras:
        # 段落包含引号对话且对话占段落主体
        m = re.search(r'[“\"]([^”\"]+)[”\"]', p)
        if m and len(m.group(1)) > 3:
            dialog_paras += 1
    return (dialog_paras / len(paras)) * 100, len(paras)

def check_dialog_length(dialogs):
    """统计平均对话字数"""
    if not dialogs:
        return 0
    lens = [len(d) for d in dialogs]
    return sum(lens) / len(lens)

def check_ai_patterns(dialogs, text):
    """检测 AI 味对话句"""
    findings = []
    for name, pat in AI_PATTERNS.items():
        matches = re.findall(pat, text)
        if matches:
            findings.append((name, matches))
    return findings

def main():
    parser = argparse.ArgumentParser(description="对话真实性质检")
    parser.add_argument("--file", required=True, help="正文 md 文件路径")
    parser.add_argument("--dialog-ratio", type=int, default=30, help="对话占比阈值%")
    args = parser.parse_args()

    try:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"❌ 文件不存在: {args.file}")
        sys.exit(1)

    print("=" * 50)
    print(f"📄 对话质检: {args.file}")
    print("=" * 50)

    # 1. 对话占比
    ratio, total_paras = check_dialog_ratio(text)
    status = "✅" if ratio >= args.dialog_ratio else "❌"
    print(f"\n1️⃣  对话占比: {ratio:.1f}% (阈值≥{args.dialog_ratio}%) {status} [{total_paras}段]")

    # 2. 平均对话字数
    dialogs = extract_dialogue(text)
    avg_len = check_dialog_length(dialogs)
    status2 = "✅" if avg_len <= 20 else "⚠️"
    print(f"2️⃣  平均对话字数: {avg_len:.0f}字 (应≤20字) {status2} [共{len(dialogs)}句对话]")

    # 3. AI 味检测
    findings = check_ai_patterns(dialogs, text)
    if findings:
        print(f"\n3️⃣  AI 味信号: ❌ 发现 {len(findings)} 类")
        for name, matches in findings:
            shown = matches[:5]
            print(f"   - {name}: {'、'.join(shown)}{'...' if len(matches)>5 else ''} ({len(matches)}处)")
    else:
        print("\n3️⃣  AI 味信号: ✅ 未发现")

    # 4. 汇总
    issues = 0
    if ratio < args.dialog_ratio:
        issues += 1
        print(f"\n💡 建议: 对话占比偏低({ratio:.0f}%<{args.dialog_ratio}%)——增加对话场景，把叙述改写成对话")
    if avg_len > 20:
        issues += 1
        print(f"💡 建议: 对话过长(均{avg_len:.0f}字)——拆短句，一句一个情绪")
    if findings:
        issues += 1
        print(f"💡 建议: 删除升华宣言/书面语/标准情绪标签，按 dialogue_realism.md §一 人味改写")

    print("\n" + "=" * 50)
    if issues == 0:
        print("✅ 结论: 对话真实感达标，可交付")
    else:
        print(f"⚠️ 结论: {issues} 项未达标，按 dialogue_realism.md 返工")
    print("=" * 50)

if __name__ == "__main__":
    main()
