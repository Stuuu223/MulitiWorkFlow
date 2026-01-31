#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
样式爬取工具
从目标网站爬取CSS样式，提取配色方案和布局结构
"""

import os
import re
import json
import requests
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
from colorsys import rgb_to_hls, hls_to_rgb
from pathlib import Path


class StyleCrawler:
    """样式爬取器"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        self.colors = []
        self.fonts = []
        self.layout_info = {}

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

    def extract_css_urls(self, html, base_url):
        """提取CSS链接"""
        soup = BeautifulSoup(html, 'html.parser')
        css_urls = []

        for link in soup.find_all('link', rel='stylesheet'):
            href = link.get('href')
            if href:
                css_urls.append(urljoin(base_url, href))

        # 提取内联style
        for style in soup.find_all('style'):
            if style.string:
                css_urls.append(('inline', style.string))

        return css_urls

    def fetch_css(self, css_urls):
        """获取CSS内容"""
        css_contents = []

        for url in css_urls:
            if isinstance(url, tuple) and url[0] == 'inline':
                css_contents.append(url[1])
                continue

            try:
                response = self.session.get(url, timeout=30)
                response.raise_for_status()
                css_contents.append(response.text)
                print(f"✅ 获取CSS: {url}")
            except Exception as e:
                print(f"⚠️  获取CSS失败: {url} - {e}")

        return css_contents

    def extract_colors(self, css_content):
        """提取颜色"""
        # 提取十六进制颜色
        hex_colors = re.findall(r'#[0-9a-fA-F]{3,8}', css_content)
        # 提取rgb/rgba颜色
        rgb_colors = re.findall(r'rgba?\([^)]+\)', css_content)
        # 提取命名颜色
        named_colors = re.findall(r':\s*(black|white|red|green|blue|yellow|orange|purple|pink|brown|gray|grey)\s*[;}]', css_content, re.IGNORECASE)

        colors = []
        for color in hex_colors:
            if len(color) == 4:  # #RGB
                r = int(color[1]*2, 16)
                g = int(color[2]*2, 16)
                b = int(color[3]*2, 16)
            else:  # #RRGGBB
                r = int(color[1:3], 16)
                g = int(color[3:5], 16)
                b = int(color[5:7], 16)
            colors.append({'value': color, 'type': 'hex', 'rgb': (r, g, b)})

        for color in rgb_colors:
            colors.append({'value': color, 'type': 'rgb'})

        for color in named_colors:
            colors.append({'value': color, 'type': 'named'})

        return colors

    def extract_fonts(self, css_content):
        """提取字体"""
        fonts = []

        # 提取font-family
        font_families = re.findall(r'font-family:\s*([^;]+);', css_content, re.IGNORECASE)
        for font in font_families:
            fonts.append({'type': 'family', 'value': font.strip()})

        # 提取font-size
        font_sizes = re.findall(r'font-size:\s*([^;]+);', css_content, re.IGNORECASE)
        for size in font_sizes:
            fonts.append({'type': 'size', 'value': size.strip()})

        return fonts

    def analyze_layout(self, html, css_content):
        """分析布局结构"""
        soup = BeautifulSoup(html, 'html.parser')
        layout_info = {}

        # 提取主要容器
        containers = []
        for tag in soup.find_all(['div', 'section', 'article', 'main', 'header', 'footer']):
            classes = tag.get('class', [])
            if any(cls in ['container', 'wrapper', 'content', 'main', 'header', 'footer'] for cls in classes):
                containers.append(tag.name + '.' + '.'.join(classes))

        layout_info['containers'] = containers

        # 提取布局CSS
        layout_patterns = [
            (r'display:\s*(flex|grid|block|inline-block);', 'display'),
            (r'justify-content:\s*([^;]+);', 'justify-content'),
            (r'align-items:\s*([^;]+);', 'align-items'),
            (r'grid-template-columns:\s*([^;]+);', 'grid-template-columns'),
            (r'flex-direction:\s*([^;]+);', 'flex-direction'),
            (r'max-width:\s*([^;]+);', 'max-width'),
            (r'width:\s*([^;]+);', 'width'),
        ]

        for pattern, key in layout_patterns:
            matches = re.findall(pattern, css_content, re.IGNORECASE)
            if matches:
                layout_info[key] = matches

        return layout_info

    def generate_color_palette(self, colors):
        """生成配色方案"""
        # 去重并统计颜色频率
        color_count = {}
        for color in colors:
            if 'rgb' in color:
                rgb = color['rgb']
                color_key = f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
                color_count[color_key] = color_count.get(color_key, 0) + 1

        # 排序取前20个
        sorted_colors = sorted(color_count.items(), key=lambda x: x[1], reverse=True)[:20]

        palette = {
            'primary': [],
            'secondary': [],
            'accent': [],
            'neutral': []
        }

        for color_hex, count in sorted_colors:
            # 处理3位简写颜色（如 #fff）
            if len(color_hex) == 4:
                color_hex = '#' + color_hex[1]*2 + color_hex[2]*2 + color_hex[3]*2
            rgb = tuple(int(color_hex[i:i+2], 16) for i in (1, 3, 5))
            hls = rgb_to_hls(*[x/255 for x in rgb])

            # 根据色相分类
            if hls[0] < 0.1 or hls[0] > 0.9:  # 红色
                palette['primary'].append(color_hex)
            elif 0.4 <= hls[0] <= 0.6:  # 绿色/青色
                palette['secondary'].append(color_hex)
            elif 0.6 <= hls[0] <= 0.8:  # 蓝色/紫色
                palette['accent'].append(color_hex)
            else:
                palette['neutral'].append(color_hex)

        # 每类最多5个
        for key in palette:
            palette[key] = palette[key][:5]

        return palette

    def crawl(self, url, output_dir='output'):
        """爬取样式"""
        print(f"🚀 开始爬取: {url}")

        # 获取网页
        html = self.fetch_page(url)
        if not html:
            return None

        # 提取CSS链接
        css_urls = self.extract_css_urls(html, url)
        print(f"📄 发现 {len(css_urls)} 个CSS文件")

        # 获取CSS内容
        css_contents = self.fetch_css(css_urls)
        all_css = '\n\n'.join(css_contents)

        # 提取颜色、字体、布局
        colors = self.extract_colors(all_css)
        fonts = self.extract_fonts(all_css)
        layout = self.analyze_layout(html, all_css)

        # 生成配色方案
        palette = self.generate_color_palette(colors)

        # 保存结果
        result = {
            'url': url,
            'colors': colors[:50],  # 限制数量
            'fonts': fonts,
            'layout': layout,
            'palette': palette,
            'css_sample': all_css[:5000]  # 保存CSS样本
        }

        # 创建输出目录
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        # 保存JSON
        json_file = output_path / 'style_data.json'
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)

        # 保存CSS样本
        css_file = output_path / 'style_sample.css'
        with open(css_file, 'w', encoding='utf-8') as f:
            f.write(all_css)

        print(f"✅ 爬取完成！")
        print(f"   - 提取颜色: {len(colors)} 个")
        print(f"   - 提取字体: {len(fonts)} 个")
        print(f"   - 输出目录: {output_path.absolute()}")

        return result


def main():
    """命令行入口"""
    import sys

    if len(sys.argv) < 2:
        print("使用方法: python crawl-style.py <URL> [output_dir]")
        print("\n示例:")
        print("  python crawl-style.py https://www.mobanwang.com/")
        print("  python crawl-style.py https://www.mobanwang.com/ ./themes/mobanwang")
        return

    url = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else 'output'

    crawler = StyleCrawler()
    result = crawler.crawl(url, output_dir)

    if result:
        print("\n📊 配色方案:")
        print(f"   主色: {result['palette']['primary']}")
        print(f"   辅色: {result['palette']['secondary']}")
        print(f"   强调色: {result['palette']['accent']}")
        print(f"   中性色: {result['palette']['neutral']}")


if __name__ == '__main__':
    main()