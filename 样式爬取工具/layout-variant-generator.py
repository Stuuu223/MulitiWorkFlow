#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
布局变体生成器
从参考网站提取布局信息，生成多种布局和样式变体
解决"看起来像同一个网站"的问题
"""

import json
import re
from pathlib import Path
from bs4 import BeautifulSoup
import requests


class LayoutVariantGenerator:
    """布局变体生成器"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })

    def fetch_page(self, url):
        """获取网页内容"""
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            response.encoding = response.apparent_encoding
            return response.text
        except Exception as e:
            print(f"❌ 获取页面失败: {e}")
            return None

    def extract_layout_structure(self, html):
        """提取布局结构"""
        soup = BeautifulSoup(html, 'html.parser')
        layout_info = {}

        # 提取主要容器结构
        containers = []
        for tag in soup.find_all(['div', 'section', 'article', 'main', 'header', 'footer']):
            classes = tag.get('class', [])
            if any(cls in ['container', 'wrapper', 'content', 'main', 'header', 'footer', 'section', 'card', 'item'] for cls in classes):
                containers.append({
                    'tag': tag.name,
                    'classes': classes,
                    'html': str(tag)[:500]  # 保存部分HTML结构
                })
        layout_info['containers'] = containers[:10]  # 限制数量

        # 提取网格布局信息
        grid_patterns = re.findall(r'grid-template-columns:\s*([^;]+);', str(soup), re.IGNORECASE)
        layout_info['grid_templates'] = grid_patterns

        # 提取Flex布局信息
        flex_patterns = re.findall(r'flex-wrap:\s*([^;]+);|flex-direction:\s*([^;]+);', str(soup), re.IGNORECASE)
        layout_info['flex_layouts'] = flex_patterns

        return layout_info

    def generate_layout_variants(self, layout_info=None):
        """生成布局变体"""
        variants = []

        # 变体1: 网格布局
        variants.append({
            'name': '网格布局',
            'type': 'grid',
            'css': '''
/* 网格布局变体 */
.content-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 24px;
    padding: 24px;
}

.content-grid .item {
    background: var(--bg-primary);
    border-radius: 12px;
    padding: 20px;
    box-shadow: var(--shadow-sm);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.content-grid .item:hover {
    transform: translateY(-4px);
    box-shadow: var(--shadow-md);
}
'''
        })

        # 变体2: 卡片布局
        variants.append({
            'name': '卡片布局',
            'type': 'card',
            'css': '''
/* 卡片布局变体 */
.content-cards {
    display: flex;
    flex-wrap: wrap;
    gap: 20px;
    padding: 20px;
}

.content-cards .card {
    flex: 0 0 calc(33.333% - 20px);
    background: var(--bg-primary);
    border-radius: 16px;
    padding: 24px;
    box-shadow: var(--shadow-md);
    border: 1px solid var(--bg-tertiary);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.content-cards .card:hover {
    transform: translateY(-8px) scale(1.02);
    box-shadow: var(--shadow-lg);
    border-color: var(--primary-color);
}
'''
        })

        # 变体3: 列表布局
        variants.append({
            'name': '列表布局',
            'type': 'list',
            'css': '''
/* 列表布局变体 */
.content-list {
    display: flex;
    flex-direction: column;
    gap: 16px;
    padding: 20px;
}

.content-list .list-item {
    display: flex;
    align-items: center;
    background: var(--bg-primary);
    border-radius: 8px;
    padding: 16px 24px;
    box-shadow: var(--shadow-sm);
    border-left: 4px solid var(--primary-color);
    transition: all 0.3s ease;
}

.content-list .list-item:hover {
    background: var(--bg-secondary);
    padding-left: 32px;
    box-shadow: var(--shadow-md);
}
'''
        })

        # 变体4: 瀑布流布局
        variants.append({
            'name': '瀑布流布局',
            'type': 'masonry',
            'css': '''
/* 瀑布流布局变体 */
.content-masonry {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    grid-auto-rows: 10px;
    gap: 20px;
    padding: 20px;
}

.content-masonry .masonry-item {
    background: var(--bg-primary);
    border-radius: 12px;
    overflow: hidden;
    box-shadow: var(--shadow-sm);
    grid-row-end: span 20;
    transition: all 0.3s ease;
}

.content-masonry .masonry-item:nth-child(2n) {
    grid-row-end: span 30;
}

.content-masonry .masonry-item:nth-child(3n) {
    grid-row-end: span 25;
}

.content-masonry .masonry-item:hover {
    transform: scale(1.03);
    box-shadow: var(--shadow-md);
}
'''
        })

        # 变体5: 侧边栏布局
        variants.append({
            'name': '侧边栏布局',
            'type': 'sidebar',
            'css': '''
/* 侧边栏布局变体 */
.content-sidebar {
    display: flex;
    gap: 24px;
    padding: 24px;
}

.content-sidebar .main {
    flex: 1;
    background: var(--bg-primary);
    border-radius: 12px;
    padding: 24px;
    box-shadow: var(--shadow-sm);
}

.content-sidebar .sidebar {
    flex: 0 0 320px;
    background: var(--bg-primary);
    border-radius: 12px;
    padding: 20px;
    box-shadow: var(--shadow-sm);
    position: sticky;
    top: 24px;
}

@media (max-width: 768px) {
    .content-sidebar {
        flex-direction: column;
    }
    .content-sidebar .sidebar {
        flex: 1;
        position: static;
    }
}
'''
        })

        return variants

    def generate_style_variants(self):
        """生成样式变体"""
        variants = []

        # 变体1: 大圆角 + 深阴影
        variants.append({
            'name': '圆润深影',
            'css': '''
/* 圆润深影变体 */
.style-rounded-deep {
    --radius-sm: 8px;
    --radius-md: 16px;
    --radius-lg: 24px;
    --shadow-sm: 0 4px 12px rgba(0, 0, 0, 0.12);
    --shadow-md: 0 8px 24px rgba(0, 0, 0, 0.15);
    --shadow-lg: 0 16px 48px rgba(0, 0, 0, 0.18);
}
'''
        })

        # 变体2: 小圆角 + 浅阴影
        variants.append({
            'name': '方正浅影',
            'css': '''
/* 方正浅影变体 */
.style-square-light {
    --radius-sm: 4px;
    --radius-md: 8px;
    --radius-lg: 12px;
    --shadow-sm: 0 2px 4px rgba(0, 0, 0, 0.05);
    --shadow-md: 0 4px 8px rgba(0, 0, 0, 0.08);
    --shadow-lg: 0 6px 12px rgba(0, 0, 0, 0.1);
}
'''
        })

        # 变体3: 无圆角 + 无阴影
        variants.append({
            'name': '极简无边',
            'css': '''
/* 极简无边变体 */
.style-minimal {
    --radius-sm: 0;
    --radius-md: 0;
    --radius-lg: 0;
    --shadow-sm: none;
    --shadow-md: none;
    --shadow-lg: none;
    border: 1px solid var(--bg-tertiary);
}
'''
        })

        # 变体4: 不规则圆角 + 彩色阴影
        variants.append({
            'name': '创意多彩',
            'css': '''
/* 创意多彩变体 */
.style-creative {
    --radius-sm: 12px 0 12px 0;
    --radius-md: 20px 4px 20px 4px;
    --radius-lg: 28px 8px 28px 8px;
    --shadow-sm: 0 4px 12px rgba(102, 126, 234, 0.2);
    --shadow-md: 0 8px 24px rgba(0, 210, 211, 0.25);
    --shadow-lg: 0 16px 48px rgba(253, 121, 168, 0.3);
}
'''
        })

        return variants

    def generate_typography_variants(self):
        """生成排版变体"""
        variants = []

        # 变体1: 大标题 + 宽间距
        variants.append({
            'name': '大气舒展',
            'css': '''
/* 大气舒展排版 */
.typo-spacious {
    --font-size-h1: 2.5rem;
    --font-size-h2: 2rem;
    --font-size-h3: 1.5rem;
    --line-height-base: 1.8;
    --letter-spacing-base: 0.02em;
    --spacing-xs: 8px;
    --spacing-sm: 16px;
    --spacing-md: 24px;
    --spacing-lg: 32px;
    --spacing-xl: 48px;
}
'''
        })

        # 变体2: 小标题 + 紧凑间距
        variants.append({
            'name': '紧凑精致',
            'css': '''
/* 紧凑精致排版 */
.typo-compact {
    --font-size-h1: 1.75rem;
    --font-size-h2: 1.5rem;
    --font-size-h3: 1.25rem;
    --line-height-base: 1.5;
    --letter-spacing-base: 0.01em;
    --spacing-xs: 4px;
    --spacing-sm: 8px;
    --spacing-md: 12px;
    --spacing-lg: 16px;
    --spacing-xl: 24px;
}
'''
        })

        # 变体3: 现代扁平
        variants.append({
            'name': '现代扁平',
            'css': '''
/* 现代扁平排版 */
.typo-modern {
    --font-size-h1: 2.25rem;
    --font-size-h2: 1.875rem;
    --font-size-h3: 1.5rem;
    --line-height-base: 1.6;
    --letter-spacing-base: 0;
    --spacing-xs: 6px;
    --spacing-sm: 12px;
    --spacing-md: 20px;
    --spacing-lg: 28px;
    --spacing-xl: 40px;
}
'''
        })

        return variants

    def generate_animation_variants(self):
        """生成动画变体"""
        variants = []

        # 变体1: 快速响应
        variants.append({
            'name': '快速响应',
            'css': '''
/* 快速响应动画 */
.anim-fast {
    --transition-fast: 0.15s ease-out;
    --transition-base: 0.2s ease-out;
    --transition-slow: 0.3s ease-out;
}
'''
        })

        # 变体2: 平滑缓慢
        variants.append({
            'name': '平滑缓慢',
            'css': '''
/* 平滑缓慢动画 */
.anim-smooth {
    --transition-fast: 0.3s ease-in-out;
    --transition-base: 0.4s ease-in-out;
    --transition-slow: 0.6s ease-in-out;
}
'''
        })

        # 变体3: 弹跳效果
        variants.append({
            'name': '弹跳效果',
            'css': '''
/* 弹跳动画 */
.anim-bounce {
    --transition-fast: 0.3s cubic-bezier(0.68, -0.55, 0.265, 1.55);
    --transition-base: 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
    --transition-slow: 0.5s cubic-bezier(0.68, -0.55, 0.265, 1.55);
}
'''
        })

        return variants

    def generate_complete_variants(self, layout_info=None):
        """生成完整组合变体"""
        layout_variants = self.generate_layout_variants(layout_info or {})
        style_variants = self.generate_style_variants()
        typography_variants = self.generate_typography_variants()
        animation_variants = self.generate_animation_variants()

        complete_variants = []

        # 组合生成多个完整变体
        combinations = [
            ('网格布局', '圆润深影', '大气舒展', '快速响应'),
            ('卡片布局', '方正浅影', '紧凑精致', '平滑缓慢'),
            ('列表布局', '极简无边', '现代扁平', '弹跳效果'),
            ('瀑布流布局', '创意多彩', '大气舒展', '快速响应'),
            ('侧边栏布局', '圆润深影', '紧凑精致', '平滑缓慢'),
        ]

        for i, (layout, style, typo, anim) in enumerate(combinations, 1):
            layout_css = next(v['css'] for v in layout_variants if v['name'] == layout)
            style_css = next(v['css'] for v in style_variants if v['name'] == style)
            typo_css = next(v['css'] for v in typography_variants if v['name'] == typo)
            anim_css = next(v['css'] for v in animation_variants if v['name'] == anim)

            complete_variants.append({
                'id': f'variant-{i}',
                'name': f'变体{i}: {layout} + {style} + {typo} + {anim}',
                'layout': layout,
                'style': style,
                'typography': typo,
                'animation': anim,
                'css': f'''
/* {layout} */
{layout_css}

/* {style} */
{style_css}

/* {typo} */
{typo_css}

/* {anim} */
{anim_css}

/* 应用到主容器 */
.main-content {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: var(--spacing-md);
    padding: var(--spacing-lg);
}}
'''
            })

        return complete_variants

    def save_variants(self, variants, output_dir='layout_variants'):
        """保存变体到文件"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        # 保存JSON
        json_file = output_path / 'layout_variants.json'
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(variants, f, indent=2, ensure_ascii=False)

        # 保存CSS文件
        for variant in variants:
            css_file = output_path / f"{variant['id']}.css"
            with open(css_file, 'w', encoding='utf-8') as f:
                f.write(f"/* {variant['name']} */\n\n")
                f.write(variant['css'])

        # 生成说明文档
        readme_file = output_path / 'README.md'
        with open(readme_file, 'w', encoding='utf-8') as f:
            f.write("# 布局变体列表\n\n")
            f.write(f"共生成 {len(variants)} 个完整布局变体\n\n")
            for variant in variants:
                f.write(f"## {variant['name']}\n")
                f.write(f"- CSS文件: `{variant['id']}.css`\n")
                f.write(f"- 布局: {variant['layout']}\n")
                f.write(f"- 样式: {variant['style']}\n")
                f.write(f"- 排版: {variant['typography']}\n")
                f.write(f"- 动画: {variant['animation']}\n\n")

        print(f"✅ 已生成 {len(variants)} 个布局变体")
        print(f"   - 输出目录: {output_path.absolute()}")
        print(f"   - 使用方法: 复制对应的variant-*.css文件到项目目录")

        return variants


def main():
    """命令行入口"""
    import sys

    if len(sys.argv) > 1:
        print("使用方法: python layout-variant-generator.py")
        print("\n生成5种完整布局变体:")
        print("  1. 网格布局 + 圆润深影 + 大气舒展 + 快速响应")
        print("  2. 卡片布局 + 方正浅影 + 紧凑精致 + 平滑缓慢")
        print("  3. 列表布局 + 极简无边 + 现代扁平 + 弹跳效果")
        print("  4. 瀑布流布局 + 创意多彩 + 大气舒展 + 快速响应")
        print("  5. 侧边栏布局 + 圆润深影 + 紧凑精致 + 平滑缓慢")
        return

    generator = LayoutVariantGenerator()
    variants = generator.generate_complete_variants()
    generator.save_variants(variants)

    print("\n📊 生成的变体:")
    for variant in variants:
        print(f"   - {variant['name']}")


if __name__ == '__main__':
    main()