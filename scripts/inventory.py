#!/usr/bin/env python3
"""盘点技能目录，生成前端用的 data.json。只读扫描，不展示任何密钥。

用法:
  python3 scripts/inventory.py --example                 # 用假数据生成 src/data.json
  python3 scripts/inventory.py --skills-dir <目录>        # 扫描自装技能目录
  python3 scripts/inventory.py --skills-dir <目录> --system-dir <目录> --out src/data.json
"""
import argparse
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CATEGORY_KEYWORDS = [
    ("视频制作", ["video", "视频", "剪辑"]),
    ("视频与音频", ["audio", "voice", "音频", "声音"]),
    ("编程开发", ["code", "github", "开发", "编程"]),
    ("办公效率", ["doc", "sheet", "文档", "表格"]),
    ("信息搜索", ["search", "搜索", "检索"]),
    ("AI创作与内容", ["write", "writer", "文案", "写作", "生图", "image"]),
    ("自动化与系统", ["system", "系统", "规则"]),
    ("自动化", ["auto", "cron", "定时", "自动"]),
    ("生活服务", ["weather", "天气", "生活"]),
    ("商业运营", ["shop", "运营", "电商"]),
    ("健康与财务", ["health", "finance", "健康", "财务"]),
]


def dir_size(path: Path) -> int:
    total = 0
    for dirpath, _dirnames, filenames in os.walk(path):
        for name in filenames:
            try:
                total += (Path(dirpath) / name).stat().st_size
            except OSError:
                pass
    return total


def read_intro(skill_dir: Path) -> str:
    """从 SKILL.md 取第一段像样的介绍，取不到就给占位（部署时由 Muse 补齐）。"""
    for candidate in ("SKILL.md", "skill.md", "README.md"):
        f = skill_dir / candidate
        if f.is_file():
            try:
                text = f.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            text = re.sub(r"^---.*?---", "", text, flags=re.S)  # 去 frontmatter
            for line in text.splitlines():
                line = line.strip().lstrip("#").strip()
                if len(line) >= 8 and not line.startswith(("http", "!", "[", "|")):
                    return line[:120]
    return "介绍待补齐：部署时由 Muse 根据技能内容自动补中文大白话介绍。"


def guess_category(name: str, intro: str) -> str:
    haystack = f"{name} {intro}".lower()
    for category, keywords in CATEGORY_KEYWORDS:
        if any(k.lower() in haystack for k in keywords):
            return category
    return "其他"


def scan_skills(base: Path, system: bool) -> list:
    items = []
    if not base.is_dir():
        return items
    for child in sorted(base.iterdir()):
        if not child.is_dir() or child.name.startswith("."):
            continue
        intro = read_intro(child)
        size = dir_size(child)
        hints = []
        if size > 5 * 1024 * 1024:
            hints.append({"kind": "oversize", "text": "超过5MB", "reason": "体积较大，粗估上下文占用高"})
        items.append({
            "id": f"{'sys' if system else 'skill'}-{child.name}",
            "name": child.name,
            "type": "skill",
            "system": system,
            "category": guess_category(child.name, intro),
            "group": "occasional",
            "sizeBytes": size,
            "intro": intro,
            "evidence": "使用依据待盘点：部署时按实际调用记录填写",
            "suggestion": "先留着，看使用情况再定。",
            "invokePhrase": f"用 {child.name} 帮我处理一下",
            "hints": hints,
        })
    return items


def main() -> int:
    parser = argparse.ArgumentParser(description="盘点技能目录生成 data.json")
    parser.add_argument("--example", action="store_true", help="用假数据示例生成")
    parser.add_argument("--skills-dir", default=str(Path.home() / "workspace" / "custom-skills"))
    parser.add_argument("--system-dir", default="", help="系统技能目录（可选，单独标注）")
    parser.add_argument("--out", default=str(ROOT / "src" / "data.json"))
    args = parser.parse_args()

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    if args.example:
        shutil.copyfile(ROOT / "src" / "data.example.json", out)
        print(f"已用假数据生成 {out}")
        return 0

    items = scan_skills(Path(args.skills_dir).expanduser(), system=False)
    system_count = 0
    if args.system_dir:
        system_items = scan_skills(Path(args.system_dir).expanduser(), system=True)
        system_count = len(system_items)
        items.extend(system_items)

    data = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "systemSkillCount": system_count,
        "items": items,
    }
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"盘点完成：自装技能 {len([i for i in items if not i['system']])} 个，系统技能 {system_count} 个 -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
