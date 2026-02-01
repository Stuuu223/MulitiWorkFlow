#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
轮播图生成器
根据项目主题自动生成相关图片的轮播图
"""

import json
from pathlib import Path
from datetime import datetime


class CarouselGenerator:
    """轮播图生成器"""

    def __init__(self):
        self.color_schemes = {
            '暖色调': {
                'primary': '#e17055',
                'secondary': '#fdcb6e',
                'accent': '#d63031',
                'gradient': 'linear-gradient(135deg, #e17055 0%, #fdcb6e 100%)',
                'keywords': ['演出', '舞台', '灯光', '观众', '掌声', '艺术', '文化', '传统']
            },
            '冷色调': {
                'primary': '#0984e3',
                'secondary': '#6c5ce7',
                'accent': '#00cec9',
                'gradient': 'linear-gradient(135deg, #0984e3 0%, #6c5ce7 100%)',
                'keywords': ['科技', '创新', '未来', '数字', '智慧', '现代', '简约', '专业']
            },
            '蓝紫渐变': {
                'primary': '#667eea',
                'secondary': '#764ba2',
                'accent': '#fd79a8',
                'gradient': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
                'keywords': ['创意', '设计', '艺术', '灵感', '梦想', '未来', '探索', '发现']
            },
            '青绿清新': {
                'primary': '#00b894',
                'secondary': '#0984e3',
                'accent': '#fdcb6e',
                'gradient': 'linear-gradient(135deg, #00b894 0%, #0984e3 100%)',
                'keywords': ['自然', '清新', '环保', '绿色', '生态', '健康', '活力', '生命']
            },
            '粉橙温暖': {
                'primary': '#fd79a8',
                'secondary': '#fdcb6e',
                'accent': '#e17055',
                'gradient': 'linear-gradient(135deg, #fd79a8 0%, #fdcb6e 100%)',
                'keywords': ['温暖', '关怀', '服务', '体验', '享受', '快乐', '愉悦', '甜蜜']
            }
        }

    def get_color_scheme(self, theme_name):
        """获取颜色方案"""
        return self.color_schemes.get(theme_name, self.color_schemes['蓝紫渐变'])

    def generate_carousel_html(self, project_name, theme_name, carousel_count=3):
        """生成轮播图HTML"""
        color_scheme = self.get_color_scheme(theme_name)
        keywords = color_scheme['keywords']
        
        carousels = []
        
        for i in range(carousel_count):
            keyword = keywords[i % len(keywords)]
            carousel = {
                'title': f'欣赏精彩{keyword}艺术',
                'subtitle': f'感受{keyword}文化的独特魅力，体验{keyword}表演的视觉盛宴',
                'gradient': color_scheme['gradient'],
                'primary_color': color_scheme['primary'],
                'secondary_color': color_scheme['secondary'],
                'accent_color': color_scheme['accent'],
                'keyword': keyword,
                'cta_text': '立即观看',
                'cta_url': '#videos'
            }
            carousels.append(carousel)

        return carousels

    def generate_carousel_css(self, theme_name):
        """生成轮播图CSS"""
        color_scheme = self.get_color_scheme(theme_name)
        
        css = f'''
/* 轮播图样式 - {theme_name}主题 */
.carousel {{
    position: relative;
    width: 100%;
    height: 500px;
    overflow: hidden;
    background: {color_scheme['gradient']};
    border-radius: 20px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
}}

.carousel-inner {{
    position: relative;
    width: 100%;
    height: 100%;
    display: flex;
    transition: transform 0.5s ease-in-out;
}}

.carousel-item {{
    min-width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 40px 60px;
    box-sizing: border-box;
    position: relative;
}}

.carousel-item::before {{
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.1);
    z-index: 1;
}}

.carousel-content {{
    position: relative;
    z-index: 2;
    max-width: 800px;
    text-align: center;
    color: white;
    animation: fadeInUp 0.8s ease-out;
}}

.carousel-content h1 {{
    font-size: 3rem;
    font-weight: 700;
    margin-bottom: 20px;
    text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
}}

.carousel-content p {{
    font-size: 1.5rem;
    margin-bottom: 30px;
    opacity: 0.95;
    text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.3);
}}

.carousel-content .cta-group {{
    display: flex;
    gap: 20px;
    justify-content: center;
}}

.carousel-content .btn {{
    padding: 16px 32px;
    font-size: 1.1rem;
    font-weight: 600;
    border-radius: 50px;
    border: none;
    cursor: pointer;
    transition: all 0.3s ease;
    text-decoration: none;
    display: inline-block;
}}

.carousel-content .btn-primary {{
    background: white;
    color: {color_scheme['primary']};
}}

.carousel-content .btn-primary:hover {{
    background: {color_scheme['secondary']};
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
}}

.carousel-content .btn-secondary {{
    background: rgba(255, 255, 255, 0.2);
    color: white;
    border: 2px solid white;
}}

.carousel-content .btn-secondary:hover {{
    background: white;
    color: {color_scheme['primary']};
    transform: translateY(-2px);
}}

.carousel-control {{
    position: absolute;
    top: 50%;
    transform: translateY(-50%);
    width: 50px;
    height: 50px;
    background: rgba(255, 255, 255, 0.3);
    border: none;
    border-radius: 50%;
    color: white;
    font-size: 24px;
    cursor: pointer;
    z-index: 3;
    transition: all 0.3s ease;
}}

.carousel-control:hover {{
    background: rgba(255, 255, 255, 0.5);
    transform: translateY(-50%) scale(1.1);
}}

.carousel-control.prev {{
    left: 20px;
}}

.carousel-control.next {{
    right: 20px;
}}

.carousel-indicators {{
    position: absolute;
    bottom: 20px;
    left: 50%;
    transform: translateX(-50%);
    display: flex;
    gap: 10px;
    z-index: 3;
}}

.indicator {{
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.5);
    border: none;
    cursor: pointer;
    transition: all 0.3s ease;
}}

.indicator.active {{
    background: white;
    width: 30px;
    border-radius: 6px;
}}

.indicator:hover {{
    background: rgba(255, 255, 255, 0.8);
}}

@keyframes fadeInUp {{
    from {{
        opacity: 0;
        transform: translateY(30px);
    }}
    to {{
        opacity: 1;
        transform: translateY(0);
    }}
}}

@media (max-width: 768px) {{
    .carousel {{
        height: 400px;
    }}
    .carousel-item {{
        padding: 20px 30px;
    }}
    .carousel-content h1 {{
        font-size: 2rem;
    }}
    .carousel-content p {{
        font-size: 1.2rem;
    }}
    .carousel-content .cta-group {{
        flex-direction: column;
    }}
    .carousel-content .btn {{
        padding: 12px 24px;
        font-size: 1rem;
    }}
}}
'''
        return css

    def generate_carousel_js(self):
        """生成轮播图JavaScript"""
        js = '''
// 轮播图功能
let currentSlide = 0;
const slides = document.querySelectorAll('.carousel-item');
const indicators = document.querySelectorAll('.indicator');
let autoPlayInterval;

function showSlide(index) {
    const inner = document.querySelector('.carousel-inner');
    inner.style.transform = `translateX(-${index * 100}%)`;
    
    indicators.forEach((ind, i) => {
        ind.classList.toggle('active', i === index);
    });
    
    currentSlide = index;
}

function nextSlide() {
    currentSlide = (currentSlide + 1) % slides.length;
    showSlide(currentSlide);
}

function prevSlide() {
    currentSlide = (currentSlide - 1 + slides.length) % slides.length;
    showSlide(currentSlide);
}

function startAutoPlay() {
    autoPlayInterval = setInterval(nextSlide, 5000);
}

function stopAutoPlay() {
    clearInterval(autoPlayInterval);
}

// 事件监听
document.querySelector('.carousel-control.next').addEventListener('click', () => {
    nextSlide();
    stopAutoPlay();
    startAutoPlay();
});

document.querySelector('.carousel-control.prev').addEventListener('click', () => {
    prevSlide();
    stopAutoPlay();
    startAutoPlay();
});

indicators.forEach((ind, index) => {
    ind.addEventListener('click', () => {
        showSlide(index);
        stopAutoPlay();
        startAutoPlay();
    });
});

// 鼠标悬停暂停自动播放
const carousel = document.querySelector('.carousel');
carousel.addEventListener('mouseenter', stopAutoPlay);
carousel.addEventListener('mouseleave', startAutoPlay);

// 启动自动播放
startAutoPlay();
'''
        return js

    def generate_complete_carousel(self, project_name, theme_name, carousel_count=3):
        """生成完整轮播图"""
        carousels = self.generate_carousel_html(project_name, theme_name, carousel_count)
        carousel_css = self.generate_carousel_css(theme_name)
        carousel_js = self.generate_carousel_js()
        
        return {
            'theme': theme_name,
            'project': project_name,
            'carousel_count': carousel_count,
            'carousels': carousels,
            'html': self._generate_carousel_html_code(carousels),
            'css': carousel_css,
            'js': carousel_js
        }

    def _generate_carousel_html_code(self, carousels):
        """生成轮播图HTML代码"""
        html = '''<!-- 轮播图组件 -->
<div class="carousel">
    <div class="carousel-inner">'''
        
        for carousel in carousels:
            html += f'''
        <div class="carousel-item">
            <div class="carousel-content">
                <h1>{carousel['title']}</h1>
                <p>{carousel['subtitle']}</p>
                <div class="cta-group">
                    <a href="{carousel['cta_url']}" class="btn btn-primary">{carousel['cta_text']}</a>
                    <a href="#about" class="btn btn-secondary">了解更多</a>
                </div>
            </div>
        </div>'''
        
        html += '''
    </div>
    <button class="carousel-control prev">&#10094;</button>
    <button class="carousel-control next">&#10095;</button>
    <div class="carousel-indicators">'''
        
        for i in range(len(carousels)):
            html += f'<button class="indicator{" active" if i == 0 else ""}"></button>'
        
        html += '''
    </div>
</div>'''
        return html

    def save_carousel(self, carousel_data, output_dir='carousels'):
        """保存轮播图到文件"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # 保存JSON
        json_file = output_path / 'carousel_data.json'
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(carousel_data, f, indent=2, ensure_ascii=False)
        
        # 保存CSS
        css_file = output_path / 'carousel.css'
        with open(css_file, 'w', encoding='utf-8') as f:
            f.write(carousel_data['css'])
        
        # 保存JS
        js_file = output_path / 'carousel.js'
        with open(js_file, 'w', encoding='utf-8') as f:
            f.write(carousel_data['js'])
        
        # 保存HTML
        html_file = output_path / 'carousel.html'
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(carousel_data['html'])
        
        # 生成说明文档
        readme_file = output_path / 'README.md'
        with open(readme_file, 'w', encoding='utf-8') as f:
            f.write(f"""# 轮播图生成结果

**项目名称**: {carousel_data['project']}
**主题**: {carousel_data['theme']}
**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## 生成的轮播图

""")
            for i, carousel in enumerate(carousel_data['carousels'], 1):
                f.write(f"### 轮播图 {i}\n")
                f.write(f"- **标题**: {carousel['title']}\n")
                f.write(f"- **副标题**: {carousel['subtitle']}\n")
                f.write(f"- **关键词**: {carousel['keyword']}\n")
                f.write(f"- **按钮文字**: {carousel['cta_text']}\n")
                f.write(f"- **链接**: {carousel['cta_url']}\n\n")

            f.write(f"""
## 使用方法

### 方式1：直接替换HTML
将 `carousel.html` 中的轮播图代码复制到 `index.html` 中。

### 方式2：分别使用文件
1. 在HTML中引入: `<link rel="stylesheet" href="carousel.css">`
2. 在HTML底部引入: `<script src="carousel.js"></script>`
3. 复制HTML代码到对应位置

---

## 生成的文件
- `carousel.html` - 轮播图HTML代码
- `carousel.css` - 轮播图样式
- `carousel.js` - 轮播图JavaScript
- `carousel_data.json` - 轮播图数据

---

**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**工具**: CarouselGenerator v1.0
""")
        
        print(f"✅ 轮播图已生成")
        print(f"   - 项目: {carousel_data['project']}")
        print(f"   - 主题: {carousel_data['theme']}")
        print(f"   - 轮播图数量: {carousel_data['carousel_count']}")
        print(f"   - 输出目录: {output_path.absolute()}")
        print(f"   - 轮播图关键词: {', '.join([c['keyword'] for c in carousel_data['carousels']])}")

        return output_path


def main():
    """命令行入口"""
    import sys

    if len(sys.argv) < 3:
        print("使用方法: python carousel-generator.py <项目名称> <主题名称> [轮播图数量]")
        print("\n示例:")
        print("  python carousel-generator.py 南京星颂梦网络科技有限公司 暖色调 3")
        print("  python carousel-generator.py 南京星颂梦网络科技有限公司 青绿清新 5")
        print("\n可选的主题:")
        for theme in ['暖色调', '冷色调', '蓝紫渐变', '青绿清新', '粉橙温暖']:
            print(f"  - {theme}")
        return

    project_name = sys.argv[1]
    theme_name = sys.argv[2]
    carousel_count = int(sys.argv[3]) if len(sys.argv) > 3 else 3

    generator = CarouselGenerator()
    carousel_data = generator.generate_complete_carousel(project_name, theme_name, carousel_count)
    generator.save_carousel(carousel_data)


if __name__ == '__main__':
    main()
