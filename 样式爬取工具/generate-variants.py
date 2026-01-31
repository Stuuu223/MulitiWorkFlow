#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主题变体生成器
基于提取的配色方案，生成多个主题变体
"""

import json
from pathlib import Path
from colorsys import rgb_to_hls, hls_to_rgb


class ThemeVariantGenerator:
    """主题变体生成器"""

    def __init__(self, style_data_file):
        with open(style_data_file, 'r', encoding='utf-8') as f:
            self.style_data = json.load(f)
        self.palette = self.style_data.get('palette', {})

    def hex_to_rgb(self, hex_color):
        """十六进制转RGB"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def rgb_to_hex(self, rgb):
        """RGB转十六进制"""
        return '#{:02x}{:02x}{:02x}'.format(int(rgb[0]), int(rgb[1]), int(rgb[2]))

    def shift_hue(self, hex_color, shift_amount):
        """调整色相"""
        rgb = self.hex_to_rgb(hex_color)
        h, l, s = rgb_to_hls(*[x/255 for x in rgb])

        # 调整色相
        h = (h + shift_amount) % 1.0

        # 转换回RGB
        new_rgb = hls_to_rgb(h, l, s)
        return self.rgb_to_hex([x*255 for x in new_rgb])

    def adjust_brightness(self, hex_color, amount):
        """调整亮度"""
        rgb = self.hex_to_rgb(hex_color)
        h, l, s = rgb_to_hls(*[x/255 for x in rgb])

        # 调整亮度
        l = max(0, min(1, l + amount))

        # 转换回RGB
        new_rgb = hls_to_rgb(h, l, s)
        return self.rgb_to_hex([x*255 for x in new_rgb])

    def generate_variant(self, variant_name, hue_shift=0, brightness_shift=0, color_transform=None):
        """生成单个变体"""
        new_palette = {}

        for category, colors in self.palette.items():
            new_palette[category] = []

            for color in colors:
                new_color = color

                if hue_shift != 0:
                    new_color = self.shift_hue(new_color, hue_shift)

                if brightness_shift != 0:
                    new_color = self.adjust_brightness(new_color, brightness_shift)

                if color_transform:
                    new_color = color_transform(new_color)

                new_palette[category].append(new_color)

        return {
            'name': variant_name,
            'palette': new_palette,
            'hue_shift': hue_shift,
            'brightness_shift': brightness_shift
        }

    def generate_all_variants(self):
        """生成所有变体"""
        variants = []

        # 变体1: 原始配色
        variants.append(self.generate_variant('原始配色', 0, 0))

        # 变体2: 色相偏移 +30度
        variants.append(self.generate_variant('暖色调', 0.08, 0))

        # 变体3: 色相偏移 -30度
        variants.append(self.generate_variant('冷色调', -0.08, 0))

        # 变体4: 亮度增加
        variants.append(self.generate_variant('明亮配色', 0, 0.15))

        # 变体5: 亮度降低
        variants.append(self.generate_variant('暗色配色', 0, -0.15))

        # 变体6: 蓝紫色系
        variants.append(self.generate_variant('蓝紫渐变', 0.6 - 0.5, 0,
            lambda c: self.shift_hue(c, 0.1) if self.hex_to_rgb(c)[0] > 100 else c))

        # 变体7: 青绿色系
        variants.append(self.generate_variant('青绿清新', 0.45 - 0.5, 0.05))

        # 变体8: 粉橙色系
        variants.append(self.generate_variant('粉橙温暖', 0.95 - 0.5, 0.05))

        # 变体9: 蓝绿色系
        variants.append(self.generate_variant('蓝绿科技', 0.55 - 0.5, 0))

        # 变体10: 紫红色系
        variants.append(self.generate_variant('紫红浪漫', 0.85 - 0.5, 0))

        return variants

    def generate_css_variables(self, variant):
        """生成CSS变量"""
        css = ":root {\n"

        # 主色
        if variant['palette'].get('primary'):
            primary = variant['palette']['primary'][0]
            css += f"    --primary-color: {primary};\n"
            css += f"    --primary-light: {self.adjust_brightness(primary, 0.2)};\n"
            css += f"    --primary-dark: {self.adjust_brightness(primary, -0.2)};\n"

        # 辅色
        if variant['palette'].get('secondary'):
            secondary = variant['palette']['secondary'][0]
            css += f"    --secondary-color: {secondary};\n"
            css += f"    --secondary-light: {self.adjust_brightness(secondary, 0.2)};\n"
            css += f"    --secondary-dark: {self.adjust_brightness(secondary, -0.2)};\n"

        # 强调色
        if variant['palette'].get('accent'):
            accent = variant['palette']['accent'][0]
            css += f"    --accent-color: {accent};\n"

        # 中性色
        if variant['palette'].get('neutral'):
            neutrals = variant['palette']['neutral']
            if len(neutrals) >= 2:
                css += f"    --text-primary: {neutrals[0]};\n"
                css += f"    --text-secondary: {neutrals[1]};\n"
            css += f"    --bg-primary: #ffffff;\n"
            css += f"    --bg-secondary: #f8f9fa;\n"

        css += "}\n\n"

        # 添加渐变
        if variant['palette'].get('primary') and variant['palette'].get('secondary'):
            primary = variant['palette']['primary'][0]
            secondary = variant['palette']['secondary'][0]
            css += f".bg-gradient-primary {{\n"
            css += f"    background: linear-gradient(135deg, {primary} 0%, {secondary} 100%);\n"
            css += f"}}\n"

        return css

    def save_variants(self, output_dir='variants'):
        """保存所有变体"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        # 生成所有变体
        variants = self.generate_all_variants()

        # 保存JSON
        json_file = output_path / 'variants.json'
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(variants, f, indent=2, ensure_ascii=False)

        # 为每个变体生成CSS
        for variant in variants:
            css_content = self.generate_css_variables(variant)
            css_file = output_path / f"theme-{variant['name']}.css"
            with open(css_file, 'w', encoding='utf-8') as f:
                f.write(f"/* {variant['name']}主题 */\n\n")
                f.write(css_content)

        # 生成汇总文件
        summary_file = output_path / 'README.md'
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write("# 主题变体列表\n\n")
            f.write(f"共生成 {len(variants)} 个主题变体\n\n")

            for i, variant in enumerate(variants, 1):
                f.write(f"## {i}. {variant['name']}\n")
                f.write(f"- CSS文件: `theme-{variant['name']}.css`\n")
                f.write(f"- 主色: {', '.join(variant['palette'].get('primary', []))}\n")
                f.write(f"- 辅色: {', '.join(variant['palette'].get('secondary', []))}\n")
                f.write(f"- 强调色: {', '.join(variant['palette'].get('accent', []))}\n\n")

        print(f"✅ 已生成 {len(variants)} 个主题变体")
        print(f"   - 输出目录: {output_path.absolute()}")
        print(f"   - 使用方法: 复制对应的theme-*.css文件到项目目录")

        return variants


def main():
    """命令行入口"""
    import sys

    if len(sys.argv) < 2:
        print("使用方法: python generate-variants.py <style_data.json> [output_dir]")
        print("\n示例:")
        print("  python generate-variants.py output/style_data.json")
        print("  python generate-variants.py output/style_data.json ./variants")
        return

    style_data_file = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else 'variants'

    if not Path(style_data_file).exists():
        print(f"❌ 文件不存在: {style_data_file}")
        return

    generator = ThemeVariantGenerator(style_data_file)
    generator.save_variants(output_dir)


if __name__ == '__main__':
    main()