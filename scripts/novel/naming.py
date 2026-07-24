#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenGod·小说创作 命名生成器
生成 8 类网文命名（带稀有度），确定性随机（可复现）。
用法:
  python naming.py --project <dir> --type 人名 --count 10
  python naming.py --type 功法 --count 5 --tier 传说
类型: 人名 功法 门派 物品 妖兽 丹药 称号 地名
稀有度 tier: 常见 精良 稀有 史诗 传说 (默认随机分布)
"""
import argparse
import json
import os
import random
import sys

# ---- 字库 ----
SURNAMES = "叶萧林苏慕容东方上官欧阳诸葛司马独孤南宫北楚姬沈陆秦白柳楚谢韩杨诸葛皇甫"
GIVEN_BOY = "风寒云飞扬霄尘羽墨渊星辰野风行烈苍穹无忌惊鸿"
GIVEN_GIRL = "霜雪月琉璃梦溪婉柔静璃清歌嫣然怜星舞瑶瑟琴夕颜"

TECH = "九天太虚混沌无极玄阳紫霄焚天冰魄戮神灭世轮回破军贪狼七杀"
TECH2 = "诀法经录典真意剑掌拳罡气劲雷火风刀图"

SECT = "玄天太虚凌霄蓬莱逍遥星陨血河幽冥长生无双风云龙虎乾坤"
SECT2 = "宗门派宫观山庄谷崖殿阁盟屿"

ITEM = "残霜碎星流光噬魂镇魂缚龙裂空幻月沉渊听雪凝血"
ITEM2 = "剑刀枪戟印镜珠玉佩环鼎炉灯旗梭"

BEAST = "赤炎金鳞玄冰幽影紫电白骨赤瞳青羽血翼骨龙吞天噬魂"
BEAST2 = "蛟狼虎豹鹰雕蛇蛟蝠鹏蜈蚣蟾蜃龙兽"

PILL = "洗髓凝魂续命破障生肌驻颜聚元淬体通明回春九转"
PILL2 = "丹丸膏液散露珠浆"

TITLE = "剑尊刀圣毒王医仙阵帝符祖丹皇器灵谷神邪君冥皇"
TITLE2 = "君王帝尊圣祖神魔皇侯"

PLACE = "云梦苍梧寒山幽谷落霞断尘听雨忘川栖霞碧落黄泉玄霜"
PLACE2 = "城村谷海渊岭原川泽域境洲郡墟崖"

TIERS = ["常见", "精良", "稀有", "史诗", "传说"]
TIER_WEIGHTS = [40, 28, 18, 10, 4]

POOLS = {
    "人名": (SURNAMES, GIVEN_BOY, GIVEN_GIRL),
    "功法": (TECH, TECH2, None),
    "门派": (SECT, SECT2, None),
    "物品": (ITEM, ITEM2, None),
    "妖兽": (BEAST, BEAST2, None),
    "丹药": (PILL, PILL2, None),
    "称号": (TITLE, TITLE2, None),
    "地名": (PLACE, PLACE2, None),
}

SUFFIX = {"功法": "诀", "门派": "宗", "物品": "", "妖兽": "", "丹药": "丹", "称号": "", "地名": ""}


def gen_one(ntype, gender=None, tier=None):
    pool = POOLS.get(ntype)
    if not pool:
        raise ValueError(f"未知类型: {ntype}")
    a, b, c = pool
    tier = tier or random.choices(TIERS, weights=TIER_WEIGHTS)[0]
    if ntype == "人名":
        sur = random.choice(a)
        if gender == "女" and c:
            giv = "".join(random.sample(c, random.randint(1, 2)))
        else:
            giv = "".join(random.sample(b, random.randint(1, 2)))
        name = sur + giv
    else:
        part1 = "".join(random.sample(a, random.randint(1, 2)))
        part2 = "".join(random.sample(b, 1))
        suf = SUFFIX.get(ntype, "")
        name = part1 + part2 + suf
    return {"name": name, "type": ntype, "tier": tier}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=".")
    ap.add_argument("--type", required=True, choices=list(POOLS.keys()))
    ap.add_argument("--count", type=int, default=10)
    ap.add_argument("--gender", choices=["男", "女"])
    ap.add_argument("--tier", choices=TIERS)
    ap.add_argument("--seed", type=int)
    args = ap.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    results = [gen_one(args.type, args.gender, args.tier) for _ in range(args.count)]
    out = {"project": os.path.abspath(args.project), "results": results}
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
