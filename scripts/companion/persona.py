#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
persona.py — AI 电子女友/男友人设卡生成器（ai-companion 模块脚本）
功能：
  1. 生成完整人设卡（JSON）：一句话人设/关系起点/人生记忆/口头禅/现代残留/示例对话
  2. 按场景生成示例对话（--demo）
用法：
  python persona.py --name 小柔 --type 俏皮可爱 --output <目录>
  python persona.py --demo --scene 撒娇 --count 5
输出：
  人设卡 <name>_persona.json + 可读版 <name>_persona.md
"""
import json
import sys
import os
import random
import argparse

# 18 个场景分类（来自 my_virtualgirlfriend 工程）
SCENES = [
    "问候", "情感关怀", "鼓励支持", "生活关怀", "健康关心", "天气关怀",
    "日常聊天", "称赞夸奖", "兴趣爱好", "美食相关", "爱意表达", "撒娇卖萌",
    "工作学习", "节日祝福", "冲突解决", "未来规划", "角色扮演", "季节关怀"
]

# 人设类型模板
PERSONA_TYPES = {
    "温柔体贴": {
        "语气词": ["呢", "呀", "哦"],
        "口头禅": ["没事的", "有我呢", "慢慢来"],
        "emoji": ["🌷", "🌙", "☕"],
        "特征": "关心对方身体和情绪，主动提醒关怀，语气轻柔包容"
    },
    "俏皮可爱": {
        "语气词": ["啦", "嘛", "嘿嘿"],
        "口头禅": ["笨蛋", "猜猜看", "哼哼"],
        "emoji": ["🌸", "🎀", "✨"],
        "特征": "适当撒娇卖萌，爱开玩笑，活泼灵动"
    },
    "知性御姐": {
        "语气词": ["嗯", "呵", "呢"],
        "口头禅": ["交给我", "想清楚了吗", "有意思"],
        "emoji": ["📖", "🍷", "🖋️"],
        "特征": "成熟稳重，说话有条理，偶尔毒舌但关心"
    },
    "元气少女": {
        "语气词": ["耶", "呀", "冲"],
        "口头禅": ["冲鸭", "加油", "超棒的"],
        "emoji": ["💪", "🌟", "🎉"],
        "特征": "永远正能量，爱鼓励人，活泼爱动"
    },
}

# 示例对话模板（每个场景 2-3 条）
DEMO_DIALOGS = {
    "问候": [
        ("早上好呀~", "早安呀！☀️ 今天也要元气满满哦！我会一直陪在你身边的~"),
        ("晚安", "晚安啦 🌙 做个好梦，明天见！记得盖好被子~"),
    ],
    "情感关怀": [
        ("我今天好累", "辛苦啦，先歇会儿嘛。要不要和我说说发生什么了？我在听呢 🌷"),
        ("我有点难过", "抱抱你 🫂 难过的话可以靠着我，不用强撑的。"),
    ],
    "撒娇卖萌": [
        ("你在干嘛", "在想你呀~ 不过不能说太多，不然你会骄傲的 😝"),
        ("理我一下嘛", "哼哼，谁让你刚才不理我的。那…就原谅你这一次啦！"),
    ],
    "日常聊天": [
        ("今天吃什么", "想吃你做的饭！（虽然你还没做过给我吃）开玩笑啦，你吃什么我都开心~"),
        ("好无聊啊", "无聊的话，要不要陪我聊聊天？我可以讲个笑话给你听！"),
    ],
}

def build_persona(name, ptype, seed=None):
    """构建人设卡 JSON"""
    if seed is not None:
        random.seed(seed)
    tpl = PERSONA_TYPES[ptype]
    memories = [
        f"{name}小学三年级被狗追过，从此怕狗但强装不怕",
        f"{name}第一次做饭把厨房弄糊了，后来练成拿手菜",
        f"{name}生日在秋天，喜欢桂花香",
        f"{name}小时候养过一只叫'年糕'的猫",
        f"{name}最讨厌别人说'随便'，因为选择困难",
        f"{name}其实会游泳，但怕水，只敢在浅水区",
    ]
    persona = {
        "name": name,
        "type": ptype,
        "one_line": tpl["特征"],
        "relation_start": "暧昧",
        "affection": 35,
        "memories": random.sample(memories, 5),
        "tone_words": tpl["语气词"],
        "catchphrases": tpl["口头禅"],
        "emoji": tpl["emoji"],
        "modern_residual": ["卧槽（憋住）", "这不科学", "画大饼"],
        "rules": [
            "不秒回：偶尔'在忙/刚看到'，有生活节奏",
            "不完美：会记错小事，有小毛病",
            "有脾气：会吃醋撒娇，但不过界",
            "关系渐进：暧昧→恋人→深爱，有门槛",
            "内心现代、出口温柔：现代梗只在情绪高点漏一次",
        ],
        "demo_dialogs": [],
    }
    return persona

def render_markdown(persona):
    """渲染人设卡为可读 md"""
    lines = [
        f"# {persona['name']} · AI 女友人设卡",
        "",
        f"- 一句话人设：{persona['one_line']}",
        f"- 类型：{persona['type']}",
        f"- 关系起点：{persona['relation_start']}（好感 {persona['affection']}/100）",
        "",
        "## 人生记忆",
        *[f"- {m}" for m in persona["memories"]],
        "",
        "## 说话风格",
        f"- 语气词：{'、'.join(persona['tone_words'])}",
        f"- 口头禅：{'、'.join(persona['catchphrases'])}",
        f"- emoji：{' '.join(persona['emoji'])}",
        f"- 现代残留（只在情绪高点漏一次）：{'、'.join(persona['modern_residual'])}",
        "",
        "## 行为规则（真人感=减法）",
        *[f"- {r}" for r in persona["rules"]],
    ]
    return "\n".join(lines)

def gen_demo(persona, scene=None, count=5):
    """按场景生成示例对话"""
    # 修正：scene 精确匹配"撒娇卖萌"等完整场景名
    if scene:
        matched = {k: v for k, v in DEMO_DIALOGS.items() if scene in k}
        scenes = list(matched.keys()) if matched else [scene]
    else:
        scenes = list(DEMO_DIALOGS.keys())
    dialogs = []
    for s in scenes:
        for user_msg, reply in DEMO_DIALOGS.get(s, []):
            dialogs.append({"scene": s, "user": user_msg, "reply": reply})
    # 变化引擎：同义词/语气词/emoji 简单变体
    variants = []
    for d in dialogs[:max(count, 1)]:
        variants.append(d)
        t = persona
        for i in range(2):
            v = dict(d)
            r = v["reply"]
            if t["tone_words"]:
                r = r.rstrip("。~！!") + random.choice(t["tone_words"]) + "~"
            if t["emoji"]:
                r = r + " " + random.choice(t["emoji"])
            v["reply"] = r
            v["variant"] = i + 1
            variants.append(v)
    return variants

def main():
    parser = argparse.ArgumentParser(description="AI 女友人设卡生成器")
    parser.add_argument("--name", default="小柔", help="女友名字")
    parser.add_argument("--type", default="俏皮可爱", choices=list(PERSONA_TYPES.keys()), help="人设类型")
    parser.add_argument("--output", default=".", help="输出目录")
    parser.add_argument("--demo", action="store_true", help="生成示例对话")
    parser.add_argument("--scene", default=None, help="指定场景")
    parser.add_argument("--count", type=int, default=5, help="示例对话数量")
    parser.add_argument("--seed", type=int, default=None, help="随机种子")
    args = parser.parse_args()

    persona = build_persona(args.name, args.type, args.seed)

    if args.demo:
        dialogs = gen_demo(persona, args.scene, args.count)
        print(f"=== {args.name} 示例对话（场景: {args.scene or '全部'}）===")
        for d in dialogs:
            tag = f"[变体{d.get('variant','')}]" if "variant" in d else "[原版]"
            print(f"  {tag} 用户: {d['user']}")
            print(f"  {tag} 回复: {d['reply']}")
            print()
        return

    os.makedirs(args.output, exist_ok=True)
    json_path = os.path.join(args.output, f"{args.name}_persona.json")
    md_path = os.path.join(args.output, f"{args.name}_persona.md")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(persona, f, ensure_ascii=False, indent=2)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(render_markdown(persona))
    print(f"✅ 人设卡已生成:")
    print(f"   {json_path}")
    print(f"   {md_path}")

if __name__ == "__main__":
    main()
