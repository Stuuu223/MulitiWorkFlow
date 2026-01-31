#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
换样式完整流程
一键完成：爬取样式 → 生成主题 → 生成布局 → 应用到项目 → 截图对比
"""

import os
import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime


class ThemeChanger:
    """换样式工具"""

    def __init__(self, project_path=None):
        self.project_path = Path(project_path) if project_path else None
        self.base_dir = Path(__file__).parent
        self.theme_variants_dir = self.base_dir / 'variants'
        self.layout_variants_dir = self.base_dir / 'layout_variants'

    def crawl_style(self, url, output_dir):
        """爬取样式"""
        print(f"🚀 第1步：爬取样式 - {url}")
        output_path = self.base_dir / output_dir
        output_path.mkdir(parents=True, exist_ok=True)

        cmd = [sys.executable, str(self.base_dir / 'crawl-style.py'), url, str(output_path)]
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            print(f"✅ 爬取完成")
            return output_path / 'style_data.json'
        else:
            print(f"❌ 爬取失败: {result.stderr}")
            return None

    def generate_color_themes(self, style_data_file, output_dir):
        """生成颜色主题"""
        print(f"🎨 第2步：生成颜色主题")
        output_path = self.base_dir / output_dir
        output_path.mkdir(parents=True, exist_ok=True)

        cmd = [sys.executable, str(self.base_dir / 'generate-variants.py'), str(style_data_file), str(output_path)]
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            print(f"✅ 生成10种颜色主题")
            return output_path
        else:
            print(f"❌ 生成失败: {result.stderr}")
            return None

    def generate_layout_variants(self):
        """生成布局变体"""
        print(f"📐 第3步：生成布局变体")
        layout_dir = self.base_dir / 'layout_variants'

        cmd = [sys.executable, str(self.base_dir / 'layout-variant-generator.py')]
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            print(f"✅ 生成5种布局变体")
            return layout_dir
        else:
            print(f"❌ 生成失败: {result.stderr}")
            return None

    def apply_theme(self, project_path, color_theme, layout_variant):
        """应用主题到项目"""
        print(f"🎯 第4步：应用主题到项目")
        print(f"   - 颜色主题: {color_theme}")
        print(f"   - 布局变体: {layout_variant}")

        project_dir = Path(project_path)
        styles_file = project_dir / 'styles.css'
        backup_file = project_dir / 'styles.css.backup'

        # 备份原文件
        if styles_file.exists():
            import shutil
            shutil.copy2(styles_file, backup_file)
            print(f"✅ 已备份原样式: {backup_file.name}")

        # 读取颜色主题（尝试多个路径）
        color_theme_file = None
        
        # 尝试1: variants/主题名/theme-主题名.css
        possible_paths = [
            self.theme_variants_dir / color_theme / f'theme-{color_theme}.css',
            self.theme_variants_dir / f'theme-{color_theme}.css',
            self.base_dir / 'variants' / color_theme / f'theme-{color_theme}.css',
            self.base_dir / 'variants' / 'mobanwang' / f'theme-{color_theme}.css',
            self.base_dir / 'variants' / 'mymoban' / f'theme-{color_theme}.css',
            self.base_dir / 'test_variants' / f'theme-{color_theme}.css',
        ]
        
        for path in possible_paths:
            if path.exists():
                color_theme_file = path
                print(f"   - 找到颜色主题: {path.relative_to(self.base_dir)}")
                break

        if not color_theme_file:
            # 列出可用的主题
            print(f"   ❌ 颜色主题文件不存在: {color_theme}")
            print(f"   📂 可用的颜色主题:")
            for theme_dir in [d for d in self.theme_variants_dir.iterdir() if d.is_dir()]:
                theme_file = theme_dir / f'theme-{theme_dir.name}.css'
                if theme_file.exists():
                    print(f"      - {theme_dir.name}")
            return False

        with open(color_theme_file, 'r', encoding='utf-8') as f:
            color_css = f.read()

        # 读取布局变体
        layout_variant_file = self.layout_variants_dir / f'variant-{layout_variant}.css'
        if not layout_variant_file.exists():
            print(f"❌ 布局变体文件不存在: {layout_variant_file}")
            return False

        with open(layout_variant_file, 'r', encoding='utf-8') as f:
            layout_css = f.read()

        # 读取原样式
        with open(styles_file, 'r', encoding='utf-8', errors='ignore') as f:
            original_css = f.read()

        # 合并样式
        new_css = f"/* {color_theme} + {layout_variant} */\n\n{color_css}\n\n{layout_css}\n\n/* ===== 原有样式 ===== */\n\n{original_css}"

        # 保存
        with open(styles_file, 'w', encoding='utf-8') as f:
            f.write(new_css)

        print(f"✅ 主题已应用: {styles_file.name}")
        return True

    def capture_screenshot(self, html_file, output_file):
        """截图（使用浏览器自动化）"""
        print(f"📸 第5步：截图对比")

        # 检查是否安装了截图工具
        # 这里使用PIL + playwright或selenium
        try:
            from PIL import ImageGrab
            import time

            # 提示用户打开浏览器并截图
            print(f"\n💡 请手动截图:")
            print(f"   1. 在浏览器中打开: {html_file}")
            print(f"   2. 按下 Win+Shift+S 截图")
            print(f"   3. 保存到: {output_file}")
            print(f"   4. 按任意键继续...")
            input()

            return True
        except ImportError:
            print(f"⚠️  未安装截图工具，请手动截图")
            return False

    def generate_comparison_report(self, project_path, before_file, after_file, color_theme, layout_variant):
        """生成对比报告"""
        print(f"📊 第6步：生成对比报告")

        report = f"""# 换样式对比报告

**项目路径**: {project_path}
**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## 主题配置

### 颜色主题
- **名称**: {color_theme}
- **文件**: theme-{color_theme}.css

### 布局变体
- **名称**: {layout_variant}
- **文件**: variant-{layout_variant}.css

---

## 变化说明

### 颜色变化
- 主色、辅色、强调色完全不同
- 渐变色系改变
- 背景色调整

### 布局变化
- 网格 vs 卡片 vs 列表 vs 瀡布流 vs 侧边栏
- 圆角大小改变
- 阴影强度改变
- 间距改变

### 视觉效果
不同项目看起来像不同的网站，解决"看起来像同一个网站"的问题。

---

## 使用建议

1. **每次换项目都换主题** - 10种颜色 × 5种布局 = 50种组合
2. **配合业务需求选择** - 网文用卡片、商城用侧边栏
3. **截图存档** - 记录每次的变化效果
4. **及时备份** - 原样式自动备份为styles.css.backup

---

## 恢复原样式

如需恢复原样式:
```bash
copy {Path(project_path) / 'styles.css.backup'} {Path(project_path) / 'styles.css'}
```

---

生成工具: ThemeChanger v1.0
"""

        report_file = Path(project_path).parent / '换样式对比报告.md'
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report)

        print(f"✅ 对比报告已生成: {report_file}")
        return True

    def restore_original(self, project_path):
        """恢复原样式"""
        project_dir = Path(project_path)
        backup_file = project_dir / 'styles.css.backup'
        styles_file = project_dir / 'styles.css'

        if backup_file.exists():
            import shutil
            shutil.copy2(backup_file, styles_file)
            print(f"✅ 已恢复原样式")
            return True
        else:
            print(f"❌ 备份文件不存在")
            return False


def main():
    """命令行入口"""
    import argparse

    parser = argparse.ArgumentParser(description='换样式完整流程')
    parser.add_argument('project', help='项目路径')
    parser.add_argument('--url', help='爬取的网站URL（可选）')
    parser.add_argument('--color', default='蓝紫渐变', help='颜色主题（默认：蓝紫渐变）')
    parser.add_argument('--layout', default='2', help='布局变体1-5（默认：2）')
    parser.add_argument('--skip-crawl', action='store_true', help='跳过爬取，使用现有主题')
    parser.add_argument('--restore', action='store_true', help='恢复原样式')

    args = parser.parse_args()

    changer = ThemeChanger(args.project)

    if args.restore:
        print("🔄 恢复原样式...")
        changer.restore_original(args.project)
        return

    print("=" * 60)
    print("        换样式完整流程")
    print("=" * 60)

    if not args.skip_crawl and args.url:
        # 第1步：爬取样式
        style_data_file = changer.crawl_style(args.url, 'temp_themes')
        if not style_data_file:
            return

        # 第2步：生成颜色主题
        theme_dir = changer.generate_color_themes(style_data_file, 'temp_variants')
        if not theme_dir:
            return

        # 第3步：生成布局变体
        layout_dir = changer.generate_layout_variants()
        if not layout_dir:
            return

    # 第4步：应用主题
    if changer.apply_theme(args.project, args.color, args.layout):
        print("\n" + "=" * 60)
        print("✅ 换样式完成！")
        print("=" * 60)

        # 第5步：提示截图
        print(f"\n💡 下一步:")
        print(f"   1. 打开浏览器查看: {Path(args.project) / 'index.html'}")
        print(f"   2. 按下 Win+Shift+S 截图对比效果")
        print(f"   3. 如需恢复原样式，运行:")
        print(f"      python change-theme.py {args.project} --restore")

        # 第6步：生成报告
        changer.generate_comparison_report(
            args.project,
            f"应用前截图.png",
            f"应用后截图.png",
            args.color,
            f"变体{args.layout}"
        )


if __name__ == '__main__':
    main()