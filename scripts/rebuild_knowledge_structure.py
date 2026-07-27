"""依据目录树重建文档结构，并迁移标题匹配的已有知识点。"""

from __future__ import annotations

import argparse
import json
import re
import shutil
from collections import defaultdict
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'

ROOTS = {
    '基础理论': 'foundation',
    '模型与表示': 'models',
    '任务与方法': 'tasks',
    '项目实战': 'projects',
}

# 旧标题与新叶子标题不完全一致时，保留最接近的已有内容。
TITLE_ALIASES = {
    'CNN 与 ResNet': 'CNN',
    'ViT': 'Vision Transformer',
    'RNN - LSTM - GRU': 'RNN',
    'Seq2Seq': 'Encoder-Decoder',
    'Encoder、Decoder、Encoder-Decoder': 'Encoder-Decoder',
    '位置编码与长上下文': '位置编码',
    '推理与 Test-time Compute': '推理优化',
    '相似度与归一化': '相似度函数',
    '量化': '量化',
    '模型服务化': '在线模型服务',
}

# 用户确认后的命名与拆分规则；重建时也必须保持一致。
LEAF_REPLACEMENTS = {
    'CNN 与 ResNet': ['卷积神经网络'],
    'ViT': ['Vision Transformer'],
    'Encoder、Decoder、Encoder-Decoder': [
        'Transformer 架构',
        'Encoder-only 架构',
        'Decoder-only 架构',
    ],
}


def slugify(title: str) -> str:
    value = re.sub(r'\s+', '-', title.strip())
    value = re.sub(r'[\\/:*?"<>|]+', '-', value)
    return value.strip('.-')


def parse_tree(tree_file: Path) -> dict[str, dict[str, list[str]]]:
    """将 Unicode 树解析为“一级板块 -> 二级分组 -> 叶子知识点”。"""
    result: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    pattern = re.compile(r'^(?P<prefix>(?:│   |    )*)(?:├── |└── )(?P<label>.+)$')
    entries: list[tuple[int, str]] = []

    for raw_line in tree_file.read_text(encoding='utf-8').splitlines():
        match = pattern.match(raw_line.rstrip())
        if not match:
            continue
        depth = len(match.group('prefix')) // 4
        entries.append((depth, match.group('label').strip()))

    paths: list[dict[int, str]] = []
    stack: dict[int, str] = {}
    for depth, label in entries:
        stack[depth] = label
        for key in [key for key in stack if key > depth]:
            del stack[key]
        paths.append(dict(stack))

    for index, (depth, label) in enumerate(entries):
        # 后一个节点比当前更深，说明当前节点仍是目录，不创建文档。
        if index + 1 < len(entries) and entries[index + 1][0] > depth:
            continue
        top_level = paths[index].get(0)
        group = paths[index].get(1)
        if top_level in ROOTS and group and label != group:
            result[top_level][group].extend(LEAF_REPLACEMENTS.get(label, [label]))

    return {category: dict(groups) for category, groups in result.items()}


def collect_existing_pages() -> dict[str, list[Path]]:
    """按 frontmatter 标题索引旧页面，供迁移时优先复用已有内容。"""
    pages: dict[str, list[Path]] = defaultdict(list)
    for path in DOCS.rglob('*.md'):
        if '.vitepress' in path.parts:
            continue
        content = path.read_text(encoding='utf-8')
        title = re.search(r'^title:\s*(.+)$', content, flags=re.MULTILINE)
        heading = re.search(r'^#\s+(.+)$', content, flags=re.MULTILINE)
        name = (title.group(1) if title else heading.group(1) if heading else '').strip()
        if name:
            pages[name].append(path)
    return pages


def initial_document(title: str, category: str, group: str) -> str:
    return f'''---
title: {title}
category: {category}
topic: {group}
difficulty: 待评估
status: 待完善
updated: {date.today().isoformat()}
tags:
  - {group}
---

# {title}

## 摘要

> 待补充：用 100～200 字说明该知识点解决的问题、核心结论和适用范围。

## 学习目标

- 理解基本定义、输入输出或关键对象。
- 掌握当前主流方法、核心原理与适用边界。
- 能将其关联到具体任务、数据、评估或工程实践。

## 核心内容

### 定义与问题边界

待补充。

### 主流方法与原理

待补充。

### 实践要点与常见问题

待补充。

## Q&A

1. 待补充。
2. 待补充。

## 相关知识

- 待补充：链接 3～6 个前置知识、模型原理、相关任务或工程实践页面。

## 参考资料

- 待补充：优先补充论文、官方文档、标准或权威教材。
'''


def section_index(category: str) -> str:
    return f'''---
title: {category}
---

# {category}

本板块按知识点组织。侧边栏中的二级分组直接列出可学习的叶子知识点；当原目录存在更深层级时，中间层仅用于分类，不单独生成重复页面。
'''


def make_sidebar(structure: dict[str, dict[str, list[str]]]) -> str:
    """生成 VitePress 可直接导入的侧栏数据。"""
    sidebar: dict[str, list[dict]] = {}
    for category, groups in structure.items():
        root = ROOTS[category]
        items = []
        for group, leaves in groups.items():
            group_path = slugify(group)
            items.append({
                'text': group,
                'collapsed': True,
                'items': [
                    {'text': leaf, 'link': f'/{root}/{group_path}/{slugify(leaf)}'}
                    for leaf in leaves
                ],
            })
        sidebar[f'/{root}/'] = items
    return 'export default ' + json.dumps(sidebar, ensure_ascii=False, indent=2) + '\n'


def rebuild(tree_file: Path, dry_run: bool) -> None:
    structure = parse_tree(tree_file)
    expected_count = sum(len(leaves) for groups in structure.values() for leaves in groups.values())
    existing = collect_existing_pages()
    matched_count = 0

    if dry_run:
        print(f'将生成 {expected_count} 个叶子知识点文档。')
        for category, groups in structure.items():
            count = sum(len(leaves) for leaves in groups.values())
            print(f'- {category}: {len(groups)} 个二级分组，{count} 个知识点')
        return

    staging = ROOT / '.knowledge-rebuild-staging'
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir()

    for category, groups in structure.items():
        root = ROOTS[category]
        category_dir = staging / root
        category_dir.mkdir(parents=True, exist_ok=True)
        (category_dir / 'index.md').write_text(section_index(category), encoding='utf-8')
        for group, leaves in groups.items():
            output_dir = staging / root / slugify(group)
            output_dir.mkdir(parents=True, exist_ok=True)
            for leaf in leaves:
                output_path = output_dir / f'{slugify(leaf)}.md'
                source_title = TITLE_ALIASES.get(leaf, leaf)
                candidates = existing.get(source_title, [])
                if candidates:
                    shutil.copy2(candidates[0], output_path)
                    matched_count += 1
                else:
                    output_path.write_text(initial_document(leaf, category, group), encoding='utf-8')

    # 用户已明确要求删除新目录中不存在的旧知识点；先完成暂存生成再替换精确目标。
    for root in ROOTS.values():
        target = DOCS / root
        if target.exists():
            shutil.rmtree(target)
        shutil.move(str(staging / root), str(target))
    staging.rmdir()
    (DOCS / '.vitepress' / 'sidebar.ts').write_text(make_sidebar(structure), encoding='utf-8')
    print(f'已生成 {expected_count} 个知识点文档，迁移 {matched_count} 个已有页面。')


def regenerate_sidebar(tree_file: Path) -> None:
    """仅更新侧栏，不改动已有知识点文档。"""
    structure = parse_tree(tree_file)
    (DOCS / '.vitepress' / 'sidebar.ts').write_text(make_sidebar(structure), encoding='utf-8')
    print('已更新侧栏。')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--tree-file', type=Path, required=True)
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--sidebar-only', action='store_true')
    args = parser.parse_args()
    if args.sidebar_only:
        regenerate_sidebar(args.tree_file)
    else:
        rebuild(args.tree_file, args.dry_run)
