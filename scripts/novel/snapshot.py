#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenGod·小说创作 快照管理
将项目（除 .snapshots 自身）复制到 .snapshots/<时间戳>。
用法:
  python snapshot.py --project <dir> save
  python snapshot.py --project <dir> list
  python snapshot.py --project <dir> restore --id <时间戳>
"""
import argparse
import os
import shutil
import sys
from datetime import datetime


def snap_dir(project):
    return os.path.join(project, ".snapshots")


def cmd_save(args):
    d = snap_dir(args.project)
    os.makedirs(d, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    dst = os.path.join(d, ts)
    # 复制除 .snapshots 外的全部内容
    for name in os.listdir(args.project):
        if name == ".snapshots":
            continue
        src = os.path.join(args.project, name)
        tgt = os.path.join(dst, name)
        if os.path.isdir(src):
            shutil.copytree(src, tgt)
        else:
            shutil.copy2(src, tgt)
    print(f"✓ 快照已保存: .snapshots/{ts}")


def cmd_list(args):
    d = snap_dir(args.project)
    if not os.path.isdir(d):
        print("无快照")
        return
    for name in sorted(os.listdir(d), reverse=True):
        print(f"  {name}")


def cmd_restore(args):
    d = snap_dir(args.project)
    src = os.path.join(d, args.id)
    if not os.path.isdir(src):
        print(f"✗ 快照不存在: {args.id}")
        return
    for name in os.listdir(src):
        s = os.path.join(src, name)
        t = os.path.join(args.project, name)
        if os.path.isdir(s):
            if os.path.isdir(t):
                shutil.rmtree(t)
            shutil.copytree(s, t)
        else:
            shutil.copy2(s, t)
    print(f"✓ 已恢复到快照 {args.id}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=".")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("save"); p.set_defaults(func=cmd_save)
    l = sub.add_parser("list"); l.set_defaults(func=cmd_list)
    r = sub.add_parser("restore")
    r.add_argument("--id", required=True); r.set_defaults(func=cmd_restore)
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
