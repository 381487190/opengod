#!/usr/bin/env python3
"""
chat_ocr_pipeline.py — 微信聊天截图批量 OCR + 对话提取管线

用途：批量处理微信聊天记录截图（OCR + 对话提取），
     用 PaddleOCR 提取文字 → 结构化为对话记录 → 输出 JSON 语料库。

依赖：paddleocr, paddlepaddle (pip install paddleocr)
用法：
  # 处理单个文件夹
  python chat_ocr_pipeline.py --input-dir "path/to/chat_screenshots_folder" --output corpus_09.json

  # 处理全部文件夹（--input-all 会扫描配置文件中的根目录）
  python chat_ocr_pipeline.py --input-all --output-dir path/to/output_corpus/

  # 只提取统计（快速模式，不保存全文）
  python chat_ocr_pipeline.py --input-all --stats-only

输出格式：
  {
    "meta": {"total_images": 3484, "processed": 3400, "failed": 84, ...},
    "images": [
      {
        "file": "(1614).jpg",
        "folder": "09.搞笑聊天记录图片5",
        "raw_text": "OCR提取的全部文字...",
        "dialogues": [
          {"speaker": "green", "text": "好啊，你去澳门啦", "position": "right"},
          {"speaker": "white", "text": "算是玩吧...", "position": "left"},
          ...
        ],
        "timestamps": ["下午4:07", "下午4:49"],
        "has_image": true,
        "has_sticker": false
      },
      ...
    ],
    "stats": {...}
  }

集成位置：opengod/scripts/companion/chat_ocr_pipeline.py
触发：用户投喂聊天截图语料时自动调用
"""

import argparse
import json
import os
import sys
import time
import re
from pathlib import Path
from collections import Counter
from datetime import datetime

# ── 配置 ──────────────────────────────────────────────
FOLDERS = {
    "09": "09.搞笑聊天记录图片5（500张图片）",
    "05": "05.搞笑聊天记录图片1（500张图片）",
    "06": "06.搞笑聊天记录图片2（500张图片）",
    "07": "07.搞笑聊天记录图片3（500张图片）",
    "08": "08.搞笑聊天记录图片4（500张图片）",
    "10": "10.搞笑聊天记录图片6（500张图片）",
    "11": "11.搞笑聊天记录图片7（235张图片）",
}
# 截图根目录：默认取系统桌面，可用环境变量 CHAT_SCREENSHOT_DIR 覆盖
DESKTOP = Path(os.environ.get("CHAT_SCREENSHOT_DIR", os.path.expanduser("~/Desktop")))
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

# ── OCR 引擎 ──────────────────────────────────────────
_ocr_engine = None


def get_ocr():
    """懒加载 OCR 引擎（首次调用时初始化，后续复用）

    引擎优先级：RapidOCR > EasyOCR > PaddleOCR
    - RapidOCR：基于 onnxruntime，纯 CPU、无 torch，Windows 最稳定（首选）
    - EasyOCR：torch 版，Python3.13+Windows 有 segfault 风险
    - PaddleOCR：PaddlePaddle 版，Windows 有 segfault 风险
    段错误无法被 try/except 捕获会直接崩溃进程，故优先 RapidOCR。
    """
    global _ocr_engine
    if _ocr_engine is None:
        # 首选 RapidOCR（onnxruntime，Windows 稳定不崩）
        try:
            from rapidocr_onnxruntime import RapidOCR
            print("[INFO] 使用 RapidOCR 引擎 (onnxruntime)...")
            _ocr_engine = RapidOCR()
            return _ocr_engine
        except ImportError:
            print("[WARN] RapidOCR 未安装，尝试 EasyOCR...")

        # 备选 EasyOCR（torch，有 segfault 风险）
        try:
            import easyocr
            print("[INFO] 使用 EasyOCR 引擎 (ch_sim+en)...")
            _ocr_engine = easyocr.Reader(['ch_sim', 'en'], gpu=False)
            return _ocr_engine
        except ImportError:
            print("[WARN] EasyOCR 未安装，尝试 PaddleOCR...")

        # 最后备选 PaddleOCR（更快但 Windows 有 segfault 风险）
        try:
            from paddleocr import PaddleOCR
            print("[INFO] 使用 PaddleOCR 引擎...")
            _ocr_engine = PaddleOCR(
                lang="ch",
                ocr_version="PP-OCRv4",
            )
            return _ocr_engine
        except Exception as e:
            print(f"[ERROR] 所有 OCR 引擎均不可用: {e}")
            sys.exit(1)
    return _ocr_engine


def ocr_image(image_path: str) -> list:
    """对单张图片执行 OCR，返回识别结果列表 [(text, confidence), ...]"""
    ocr = get_ocr()

    # 检测引擎类型并调用对应 API
    ocr_type = type(ocr).__module__

    if "rapidocr" in ocr_type or "RapidOCR" in type(ocr).__name__:
        # RapidOCR API: result = ([box, text, score], ...), elapse
        result, _ = ocr(image_path)
        if not result:
            return []
        return [(item[1], float(item[2])) for item in result]

    elif "paddleocr" in ocr_type:
        # PaddleOCR API
        result = ocr.ocr(image_path, cls=True)
        if not result or not result[0]:
            return []
        return [(line[1][0], line[1][1]) for line in result[0]]

    elif "easyocr" in ocr_type:
        # EasyOCR API
        results = ocr.readtext(image_path)
        return [(text, conf) for (bbox, text, conf) in results]

    else:
        raise ValueError(f"未知 OCR 引擎类型: {ocr_type}")


# ── 对话结构化 ────────────────────────────────────────

def parse_dialogues(raw_lines: list, image_path: str = "") -> list:
    """
    将 OCR 原始行文本解析为结构化对话。

    关键策略：微信聊天截图中，每个气泡基本对应 OCR 的一行文本。
    因此【每行 = 一条消息】，不合并——这样才能得到真实的"逐条消息
    长度分布"（这是提炼 '60% 回复 ≤5 字' 等规律的核心数据基础）。

    步骤：
    1. 过滤系统消息（时间戳、运营商、电量、水印等）
    2. 跳过低置信度行（conf < 0.5）
    3. 每行作为独立 turn 输出
    4. 说话人：纯 OCR 文本无法可靠区分左右气泡，标记 unknown；
       若后续需要可按图像气泡颜色二次分析。
    """
    dialogues = []
    seq = 0
    for text, conf in raw_lines:
        text = text.strip()
        if not text or conf < 0.5:
            continue
        if is_system_message(text):
            continue
        seq += 1
        dialogues.append({
            "speaker": "unknown",
            "text": text,
            "seq": seq,
        })
    return dialogues


def is_system_message(text: str) -> bool:
    """判断是否为系统消息/无关文本"""
    sys_patterns = [
        r"^[\d]{1,2}:[\d]{2}$",  # 时间戳 "12:18"
        r"^\d{4}年\d{1,2}月\d{1,2}日",  # 日期
        r"^4G\+", r"^中国移动", r"^中国联通", r"^中国电信",  # 运营商
        r"^\d{1,3}%$",  # 电量 "54%"
        r"^0\.1K/s", r"^0\.09K/s",  # 网速
        r"^(微信|QQ|TIM)",  # App名
        r"^\d+$",  # 纯数字（可能为页码等）
        r"^企鹅号|^头条@|^知乎@",  # 水印
        r"^相关推荐$",
        r"^转发$|^评论$|^点赞$",
        r"^发送$",
    ]
    return any(re.match(p, text) for p in sys_patterns)


def guess_speaker(text: str) -> str:
    """
    启发式判断说话人。
    
    注意：这是近似判断。精确判断需要图像分析（气泡颜色）。
    当前策略：无法从纯文本可靠判断，标记为 unknown。
    后续可接入图像模型分析气泡颜色。
    """
    # 这里我们实际无法从纯 OCR 文本判断左右气泡
    # 返回 unknown 让上层处理
    return "unknown"


def extract_stats(dialogues: list, raw_text: str) -> dict:
    """从对话中提取统计指标"""
    if not dialogues:
        return {}

    lengths = [len(d["text"]) for d in dialogues]
    total = len(dialogues)

    # 字符级别统计
    all_text = raw_text
    emoji_count = len(re.findall(r"[😀-🙏🌀-🗿🚀-🛿☀-♿]|[\U0001F300-\U0001F9FF]", all_text))
    profanity = len(re.findall(r"[tT][mM]|他妈|卧槽|傻|滚|操|靠|尼玛|去死", all_text))

    return {
        "total_turns": total,
        "avg_length": sum(lengths) / total if total > 0 else 0,
        "max_length": max(lengths) if lengths else 0,
        "min_length": min(lengths) if lengths else 0,
        "single_char_count": sum(1 for l in lengths if l <= 1),
        "le5_count": sum(1 for l in lengths if l <= 5),
        "ge20_count": sum(1 for l in lengths if l >= 20),
        "emoji_approx": emoji_count,
        "profanity_count": profanity,
        "length_distribution": {
            "1": sum(1 for l in lengths if l == 1),
            "2-5": sum(1 for l in lengths if 2 <= l <= 5),
            "6-10": sum(1 for l in lengths if 6 <= l <= 10),
            "11-20": sum(1 for l in lengths if 11 <= l <= 20),
            "21+": sum(1 for l in lengths if l >= 20),
        },
    }


# ── 批量处理 ──────────────────────────────────────────

def process_folder(folder_name: str, folder_path: Path, output_path: Path = None, stats_only: bool = False):
    """处理单个文件夹中的所有图片"""
    image_files = []
    for ext in IMAGE_EXTS:
        image_files.extend(folder_path.glob(f"*{ext}"))
    image_files.sort()

    print(f"\n{'='*60}")
    print(f"处理文件夹: {folder_name}")
    print(f"图片数量: {len(image_files)}")
    print(f"{'='*60}")

    results = []
    global_stats = {
        "total": len(image_files),
        "success": 0,
        "failed": 0,
        "empty": 0,
        "total_dialogue_turns": 0,
        "total_chars": 0,
        "length_counter": Counter(),
        "profanity_total": 0,
        "emoji_total": 0,
    }

    start_time = time.time()

    for i, img_path in enumerate(image_files, 1):
        try:
            # OCR
            ocr_result = ocr_image(str(img_path))

            if not ocr_result:
                global_stats["empty"] += 1
                if i % 50 == 0 or i == len(image_files):
                    elapsed = time.time() - start_time
                    speed = i / elapsed if elapsed > 0 else 0
                    print(f"  [{i}/{len(image_files)}] {img_path.name} → 空 (速度:{speed:.1f}张/s)")
                continue

            raw_text = "\n".join(t for t, c in ocr_result)
            dialogues = parse_dialogues(ocr_result, str(img_path))
            stats = extract_stats(dialogues, raw_text)

            entry = {
                "file": img_path.name,
                "folder": folder_name,
                "raw_text": raw_text,
                "dialogue_count": len(dialogues),
                "dialogues": dialogues if not stats_only else [],
                "stats": stats,
            }
            results.append(entry)

            # 更新全局统计
            global_stats["success"] += 1
            global_stats["total_dialogue_turns"] += len(dialogues)
            global_stats["total_chars"] += len(raw_text)
            if stats:
                global_stats["profanity_total"] += stats.get("profanity_count", 0)
                global_stats["emoji_total"] += stats.get("emoji_approx", 0)

            # 进度报告
            if i % 50 == 0 or i == len(image_files):
                elapsed = time.time() - start_time
                speed = i / elapsed if elapsed > 0 else 0
                eta = (len(image_files) - i) / speed if speed > 0 else 0
                print(f"  [{i}/{len(image_files)}] {img_path.name} → {len(dialogues)}轮对话 (速度:{speed:.1f}张/s ETA:{eta:.0f}s)")

        except Exception as e:
            global_stats["failed"] += 1
            print(f"  [FAIL] {img_path.name}: {e}")
            if i % 50 == 0:
                elapsed = time.time() - start_time
                speed = i / elapsed if elapsed > 0 else 0
                print(f"  [{i}/{len(image_files)}] (速度:{speed:.1f}张/s)")

    # 输出结果
    elapsed = time.time() - start_time
    global_stats["elapsed_seconds"] = round(elapsed, 1)
    global_stats["speed_tps"] = round(len(image_files) / elapsed, 2) if elapsed > 0 else 0

    output = {
        "meta": {
            "folder": folder_name,
            "folder_path": str(folder_path),
            "generated_at": datetime.now().isoformat(),
            **global_stats,
        },
        "images": results,
    }

    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)
        print(f"\n✅ 已保存: {output_path}")
    elif not stats_only:
        # 默认输出路径
        default_out = DESKTOP / f"SoNovel/chat_corpus/corpus_{folder_name}.json"
        default_out.parent.mkdir(parents=True, exist_ok=True)
        with open(default_out, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)
        print(f"\n✅ 已保存: {default_out}")

    # 打印摘要
    print(f"\n--- {folder_name} 处理摘要 ---")
    print(f"  成功: {global_stats['success']} / 总计: {global_stats['total']} / 失败: {global_stats['failed']} / 空: {global_stats['empty']}")
    print(f"  对话轮次总计: {global_stats['total_dialogue_turns']}")
    print(f"  文字总量: {global_stats['total_chars']} 字符")
    print(f"  耗时: {elapsed:.1f}s | 速度: {global_stats['speed_tps']} 张/s")

    return output


def main():
    parser = argparse.ArgumentParser(
        description="微信聊天截图批量 OCR + 对话提取管线 (opengod/scripts/companion/)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python chat_ocr_pipeline.py --input-all --output-dir ./corpus/
  python chat_ocr_pipeline.py --input-dir "./09.搞笑/" --output corpus_09.json
  python chat_ocr_pipeline.py --input-all --stats-only
        """,
    )
    parser.add_argument("--input-dir", type=str, help="单个输入文件夹路径")
    parser.add_argument("--input-all", action="store_true", help="处理全部 7 个文件夹")
    parser.add_argument("--output", type=str, help="输出 JSON 文件路径")
    parser.add_argument("--output-dir", type=str, help="输出目录（--input-all 时每个文件夹生成一个文件）")
    parser.add_argument("--stats-only", action="store_true", help="只统计不保存全文（节省空间）")
    args = parser.parse_args()

    print("=" * 60)
    print("  OpenGod 微信聊天截图 OCR 管线 v1.0")
    print(f"  时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    if args.input_all:
        out_dir = Path(args.output_dir) if args.output_dir else DESKTOP / "SoNovel/chat_corpus"
        all_results = {}
        for key, fname in FOLDERS.items():
            folder_path = DESKTOP / fname
            if not folder_path.exists():
                print(f"[SKIP] 文件夹不存在: {fname}")
                continue
            out_path = out_dir / f"corpus_{key}.json"
            result = process_folder(key, folder_path, out_path, args.stats_only)
            all_results[key] = result["meta"]

        # 汇总报告
        summary_path = out_dir / "_summary.json"
        with open(summary_path, "w", encoding="utf-8") as f:
            json.dump({
                "generated_at": datetime.now().isoformat(),
                "folders": all_results,
                "grand_total_images": sum(v["total"] for v in all_results.values()),
                "grand_total_dialogues": sum(v["total_dialogue_turns"] for v in all_results.values()),
                "grand_total_chars": sum(v["total_chars"] for v in all_results.values()),
            }, f, ensure_ascii=False, indent=2)
        print(f"\n📊 汇总报告: {summary_path}")

    elif args.input_dir:
        folder_path = Path(args.input_dir)
        out_path = Path(args.output) if args.output else None
        folder_name = folder_path.name
        process_folder(folder_name, folder_path, out_path, args.stats_only)

    else:
        parser.print_help()
        print("\n[ERROR] 请指定 --input-dir 或 --input-all")
        sys.exit(1)


if __name__ == "__main__":
    main()
