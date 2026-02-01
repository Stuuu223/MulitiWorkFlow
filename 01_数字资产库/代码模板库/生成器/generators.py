#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统一项目生成器 - 具体实现
包含网文平台生成器和信息发布平台生成器的重构版本
"""

import os
import shutil
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any
from unified_generator import BaseGenerator, GeneratorFactory, TemplateEngine


# ====================================
# 网文平台生成器（重构版）
# ====================================

class WenWenPlatformGenerator(BaseGenerator):
    """网文平台生成器 - 继承自 BaseGenerator"""
    
    def __init__(self):
        super().__init__()
        self.template_engine = TemplateEngine()
        self.video_list = []
        self.project_info = {}
    
    def validate_config(self, config: dict) -> bool:
        """验证网文平台配置"""
        # 必填字段
        required_fields = ['project_type', 'company', 'wenwen_config']
        for field in required_fields:
            if field not in config:
                print(f"❌ 缺少必填字段: {field}")
                return False
        
        # 验证公司信息
        company = config.get('company', {})
        required_company_fields = ['name', 'icp_number', 'address', 'phone', 'email']
        for field in required_company_fields:
            if field not in company:
                print(f"❌ company 缺少 {field}")
                return False
        
        return True
    
    def prepare_resources(self, config: dict) -> None:
        """准备资源文件"""
        print("📦 准备资源文件...")
        
        # 处理视频文件
        wenwen_config = config.get('wenwen_config', {})
        video_source_dir = wenwen_config.get('video_source_dir')
        
        if video_source_dir and os.path.exists(video_source_dir):
            self._process_videos(video_source_dir)
        else:
            print("⚠️ 未找到视频源目录，将生成示例数据")
            self._generate_sample_videos()
    
    def _process_videos(self, source_dir: str) -> None:
        """处理视频文件"""
        source_path = Path(source_dir)
        self.video_list = []
        
        for video_file in source_path.rglob('*.mp4'):
            size = video_file.stat().st_size
            self.video_list.append({
                'filename': video_file.name,
                'name': video_file.stem,
                'size': size,
                'description': '精彩的表演内容',
                'performer': '表演者',
                'category': '表演'
            })
        
        print(f"📹 找到 {len(self.video_list)} 个视频文件")
    
    def _generate_sample_videos(self) -> None:
        """生成示例视频数据"""
        self.video_list = [
            {
                'filename': '示例视频1.mp4',
                'name': '示例视频1',
                'size': 52428800,
                'description': '示例表演内容',
                'performer': '示例表演者',
                'category': '表演'
            }
        ]
    
    def generate(self, config: dict, output_dir: str) -> dict:
        """生成网文平台项目"""
        print(f"🚀 开始生成网文平台项目...")
        
        # 初始化config_manager
        from unified_generator import ConfigManager
        self.config_manager = ConfigManager()
        self.config_manager.config = config
        
        self.project_path = Path(output_dir)
        self.project_path.mkdir(parents=True, exist_ok=True)
        
        result = {
            'pages': [],
            'assets': [],
            'videos': len(self.video_list),
            'errors': []
        }
        
        try:
            # 1. 复制视频文件
            self._copy_videos(output_dir)
            
            # 2. 生成HTML页面
            wenwen_config = config.get('wenwen_config', {})
            pages = wenwen_config.get('pages', [
                'index', 'login', 'register', 'service-agreement',
                'privacy-policy', 'dispute-resolution', 'minor-protection',
                'recharge-center', 'admin'
            ])
            
            for page in pages:
                page_file = self._generate_page(page, config)
                result['pages'].append(page_file)
            
            # 3. 生成样式文件（从模板复制）
            self._generate_styles(config, output_dir)
            result['assets'].append('styles.css')
            
            # 4. 生成脚本文件（从模板复制）
            self._generate_scripts(config, output_dir)
            result['assets'].append('script.js')
            
            # 5. 复制资源文件
            self._copy_assets(output_dir)
            result['assets'].extend(['logo.png', 'favicon.ico'])
            
            # 6. 生成轮播图主题
            self._generate_carousel_theme(config, output_dir)
            result['assets'].append('carousel_theme.css')
            
            # 7. 生成报告
            self._generate_report(config, output_dir)
            
        except Exception as e:
            result['errors'].append(str(e))
            import traceback
            traceback.print_exc()
        
        return result
    
    def _copy_videos(self, output_dir: str) -> None:
        """复制视频文件到输出目录"""
        wenwen_config = self.config_manager.get('wenwen_config', {})
        video_source_dir = wenwen_config.get('video_source_dir')
        
        if video_source_dir and os.path.exists(video_source_dir):
            source_path = Path(video_source_dir)
            target_path = Path(output_dir)
            target_path.mkdir(parents=True, exist_ok=True)
            
            for video_file in source_path.rglob('*.mp4'):
                shutil.copy2(video_file, target_path / video_file.name)
    
    def _generate_page(self, page_name: str, config: dict) -> str:
        """生成单个页面"""
        company = config.get('company', {})
        wenwen_config = config.get('wenwen_config', {})
        
        if page_name == 'index':
            return self._generate_index_html(config)
        elif page_name == 'login':
            return self._generate_login_html(config)
        elif page_name == 'register':
            return self._generate_register_html(config)
        else:
            return self._generate_other_page(page_name, config)
    
    def _generate_index_html(self, config: dict) -> str:
        """生成主页"""
        company = config.get('company', {})
        wenwen_config = config.get('wenwen_config', {})
        
        content_type = wenwen_config.get('content_type', '网络表演')
        welcome_message = wenwen_config.get('welcome_message', '欣赏精彩表演艺术')
        
        # 生成视频卡片
        video_cards = '\n'.join(self._generate_video_card(video, i) for i, video in enumerate(self.video_list))
        
        html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{company.get('name', '')}</title>
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="styles.css">
    <link rel="stylesheet" href="carousel_theme.css">
</head>
<body>
    <!-- 导航栏 -->
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">
                <img src="logo.png" alt="Logo" class="logo">
            </div>
            <ul class="nav-menu">
                <li><a href="index.html" class="active">首页</a></li>
                <li><a href="#performances">{content_type}</a></li>
                <li><a href="service-agreement.html">服务协议</a></li>
                <li><a href="privacy-policy.html">隐私政策</a></li>
                <li><a href="dispute-resolution.html">纠纷处理</a></li>
                <li><a href="minor-protection.html">未成年保护</a></li>
                <li><a href="recharge-center.html">充值中心</a></li>
            </ul>
            <div class="auth-buttons" id="authButtons">
                <a href="login.html" class="btn btn-primary">登录</a>
                <a href="register.html" class="btn btn-secondary">注册</a>
            </div>
            <div class="user-info" id="userInfo" style="display: none;">
                <span id="displayUsername"></span>
                <button class="btn btn-logout" onclick="logout()">退出</button>
            </div>
        </div>
    </nav>

    <!-- 主内容区 -->
    <main class="main-content">
        <div class="container">
            <div class="content-layout">
                <!-- 左侧主要内容 -->
                <div class="main-column">
                    <!-- 轮播图 -->
                    <div class="carousel" tabindex="0">
                        <div class="carousel-decoration"></div>
                        <div class="carousel-decoration"></div>
                        <div class="carousel-progress"></div>
                        <div class="carousel-floating-card"></div>
                        <div class="carousel-floating-card"></div>
                        <div class="carousel-touch-hint">← 滑动切换 →</div>
                        <div class="carousel-keyboard-hint">← → 切换 | 空格 暂停</div>
                        <div class="carousel-inner">
                            <div class="carousel-item">
                                <div class="carousel-content">
                                    <h1>欢迎来到{company.get('name', '')}{content_type}平台</h1>
                                    <p>{welcome_message}</p>
                                    <div class="cta-group">
                                        <a href="#performances" class="btn btn-primary">立即观看</a>
                                        <a href="#about" class="btn btn-secondary">了解更多</a>
                                    </div>
                                </div>
                            </div>
                            <div class="carousel-item">
                                <div class="carousel-content">
                                    <h1>传承传统音乐文化</h1>
                                    <p>手风琴、芦笙、葫芦丝等精彩表演</p>
                                    <div class="cta-group">
                                        <a href="#performances" class="btn btn-primary">立即观看</a>
                                        <a href="#about" class="btn btn-secondary">了解更多</a>
                                    </div>
                                </div>
                            </div>
                            <div class="carousel-item">
                                <div class="carousel-content">
                                    <h1>专业演奏家倾情演绎</h1>
                                    <p>精彩作品展示</p>
                                    <div class="cta-group">
                                        <a href="#performances" class="btn btn-primary">立即观看</a>
                                        <a href="#about" class="btn btn-secondary">了解更多</a>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <button class="carousel-control prev" aria-label="上一张">&#10094;</button>
                        <button class="carousel-control next" aria-label="下一张">&#10095;</button>
                        <div class="carousel-indicators">
                            <button class="indicator active" aria-label="第1张"></button>
                            <button class="indicator" aria-label="第2张"></button>
                            <button class="indicator" aria-label="第3张"></button>
                        </div>
                        <button class="carousel-pause" aria-label="暂停播放">❚❚</button>
                    </div>

                    <!-- 欢迎横幅 -->
                    <div class="welcome-banner">
                        <h1>发现精彩表演艺术</h1>
                        <p>汇集优秀演奏家作品，传承和弘扬传统文化</p>
                        <a href="#performances" class="btn btn-primary btn-large">浏览全部</a>
                    </div>

                    <!-- 统计数据 -->
                    <section class="stats-grid">
                        <div class="stat-card">
                            <h3>{len(self.video_list)}</h3>
                            <p>精彩视频</p>
                        </div>
                        <div class="stat-card">
                            <h3>3</h3>
                            <p>{content_type}类别</p>
                        </div>
                        <div class="stat-card">
                            <h3>3</h3>
                            <p>专业演奏家</p>
                        </div>
                        <div class="stat-card">
                            <h3>100%</h3>
                            <p>原创内容</p>
                        </div>
                    </section>

                    <!-- 网络表演栏目 -->
                    <section class="section-block" id="performances">
                        <div class="section-header">
                            <h2 class="section-title">🎵 {content_type}</h2>
                        </div>
                        <div class="video-grid">
{video_cards}
                        </div>
                    </section>

                    <!-- 平台优势 -->
                    <section class="section-block">
                        <div class="section-header">
                            <h2 class="section-title">✨ 平台优势</h2>
                        </div>
                        <div class="features-grid">
                            <div class="feature-card feature-card-1">
                                <div class="feature-badge">01</div>
                                <div class="feature-icon">🎵</div>
                                <h3>匠心演奏</h3>
                                <p>传承千年民族音乐精髓，用心灵诠释每一个音符</p>
                            </div>
                            <div class="feature-card feature-card-2">
                                <div class="feature-badge">02</div>
                                <div class="feature-icon">🌟</div>
                                <h3>独家创作</h3>
                                <p>每一段旋律都独一无二，只为懂音乐的您而作</p>
                            </div>
                            <div class="feature-card feature-card-3">
                                <div class="feature-badge">03</div>
                                <div class="feature-icon">🎬</div>
                                <h3>影院级画质</h3>
                                <p>4K超高清录制，捕捉每一个演奏细节</p>
                            </div>
                            <div class="feature-card feature-card-4">
                                <div class="feature-badge">04</div>
                                <div class="feature-icon">📱</div>
                                <h3>随时畅享</h3>
                                <p>打破时空限制，想听就听</p>
                            </div>
                        </div>
                    </section>
                </div>

                <!-- 右侧边栏 -->
                <div class="sidebar">
                    <div class="sidebar-widget">
                        <h3>🔥 热门排行</h3>
                        <ul class="hot-list">
                            {self._generate_hot_list()}
                        </ul>
                    </div>
                </div>
            </div>
        </div>
    </main>

    <!-- 页脚 -->
    <footer class="footer">
        <div class="container">
            <div class="footer-section">
                <h3>关于我们</h3>
                <ul>
                    <li><a href="index.html">公司介绍</a></li>
                    <li><a href="#performances">{content_type}内容</a></li>
                    <li><a href="index.html">平台特色</a></li>
                </ul>
            </div>
            <div class="footer-section">
                <h3>服务支持</h3>
                <ul>
                    <li><a href="service-agreement.html">服务协议</a></li>
                    <li><a href="privacy-policy.html">隐私政策</a></li>
                    <li><a href="dispute-resolution.html">纠纷处理</a></li>
                    <li><a href="minor-protection.html">未成年保护</a></li>
                </ul>
            </div>
            <div class="footer-section">
                <h3>联系我们</h3>
                <ul>
                    <li>电话：{company.get('phone', '')}</li>
                    <li>邮箱：{company.get('email', '')}</li>
                    <li>地址：{company.get('address', '')}</li>
                </ul>
            </div>
            <div class="footer-section">
                <h3>外部链接</h3>
                <ul>
                    <li><a href="https://jbts.mct.gov.cn/" target="_blank">12318举报平台</a></li>
                    <li><a href="https://zwfw.mct.gov.cn/wycx/whscjydw/" target="_blank">文化市场查询</a></li>
                </ul>
            </div>
            <div class="footer-bottom">
                <p>© {datetime.now().year} {company.get('name', '')} 版权所有</p>
                <p><a href="https://beian.miit.gov.cn/" target="_blank">{company.get('icp_number', '')}</a></p>
            </div>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>"""
        
        output_file = self.project_path / 'index.html'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        return 'index.html'
    
    def _generate_video_card(self, video: dict, index: int) -> str:
        """生成视频卡片HTML"""
        size_mb = round(video.get('size', 0) / (1024 * 1024), 1)
        style_num = (index % 3) + 1  # 循环使用3种样式
        
        return f"""                            <div class="video-card video-card-style-{style_num}">
                                <div class="video-player">
                                    <video controls>
                                        <source src="{video['filename']}" type="video/mp4">
                                        您的浏览器不支持视频播放
                                    </video>
                                </div>
                                <div class="video-info">
                                    <h3>{video['name']}</h3>
                                    <p>{video['description']}</p>
                                    <div class="video-meta">
                                        <span>{video['performer']}</span>
                                        <span>•</span>
                                        <span>{size_mb}MB</span>
                                    </div>
                                </div>
                            </div>"""
    
    def _generate_hot_list(self) -> str:
        """生成热门排行"""
        if not self.video_list:
            return ""
        
        items = []
        for i, video in enumerate(self.video_list[:5], 1):
            rank_class = f"rank-{i}" if i <= 3 else "rank-other"
            items.append(f"""                            <li class="hot-list-item">
                                <span class="rank-badge {rank_class}">{i}</span>
                                <div class="hot-list-info">
                                    <h4>{video['name']}</h4>
                                    <span>{video['category']}</span>
                                </div>
                            </li>""")
        
        return '\n'.join(items)
    
    def _generate_login_html(self, config: dict) -> str:
        """生成登录页面"""
        company = config.get('company', {})
        wenwen_config = config.get('wenwen_config', {})
        content_type = wenwen_config.get('content_type', '网络表演')
        
        html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>登录 - {company.get('name', '')}</title>
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">
                <img src="logo.png" alt="Logo" class="logo">
            </div>
            <ul class="nav-menu">
                <li><a href="index.html">首页</a></li>
                <li><a href="index.html#performances">{content_type}</a></li>
                <li><a href="service-agreement.html">服务协议</a></li>
                <li><a href="privacy-policy.html">隐私政策</a></li>
                <li><a href="dispute-resolution.html">纠纷处理</a></li>
                <li><a href="minor-protection.html">未成年保护</a></li>
                <li><a href="recharge-center.html">充值中心</a></li>
            </ul>
            <div class="auth-buttons" id="authButtons">
                <a href="login.html" class="btn btn-primary">登录</a>
                <a href="register.html" class="btn btn-secondary">注册</a>
            </div>
            <div class="user-info" id="userInfo" style="display: none;">
                <span id="displayUsername"></span>
                <button class="btn btn-logout" onclick="logout()">退出</button>
            </div>
        </div>
    </nav>

    <main class="main-content">
        <div class="container">
            <div class="form-container">
                <h1>用户登录</h1>
                <form id="loginForm" onsubmit="login(event)">
                    <div class="form-group">
                        <label for="username">用户名</label>
                        <input type="text" id="username" placeholder="请输入用户名" required>
                    </div>
                    <div class="form-group">
                        <label for="password">密码</label>
                        <input type="password" id="password" placeholder="请输入密码" required>
                    </div>
                    <button type="submit" class="form-submit">登录</button>
                </form>
                <div class="form-footer">
                    <p>还没有账号？<a href="register.html">立即注册</a></p>
                </div>
            </div>
        </div>
    </main>

    <footer class="footer">
        <div class="container">
            <div class="footer-bottom">
                <p>© {datetime.now().year} {company.get('name', '')} 版权所有</p>
                <p><a href="https://beian.miit.gov.cn/" target="_blank">{company.get('icp_number', '')}</a></p>
            </div>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>"""
        
        output_file = self.project_path / 'login.html'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        return 'login.html'
    
    def _generate_register_html(self, config: dict) -> str:
        """生成注册页面"""
        company = config.get('company', {})
        wenwen_config = config.get('wenwen_config', {})
        content_type = wenwen_config.get('content_type', '网络表演')
        
        html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>注册 - {company.get('name', '')}</title>
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">
                <img src="logo.png" alt="Logo" class="logo">
            </div>
            <ul class="nav-menu">
                <li><a href="index.html">首页</a></li>
                <li><a href="index.html#performances">{content_type}</a></li>
                <li><a href="service-agreement.html">服务协议</a></li>
                <li><a href="privacy-policy.html">隐私政策</a></li>
                <li><a href="dispute-resolution.html">纠纷处理</a></li>
                <li><a href="minor-protection.html">未成年保护</a></li>
                <li><a href="recharge-center.html">充值中心</a></li>
            </ul>
            <div class="auth-buttons" id="authButtons">
                <a href="login.html" class="btn btn-primary">登录</a>
                <a href="register.html" class="btn btn-secondary">注册</a>
            </div>
            <div class="user-info" id="userInfo" style="display: none;">
                <span id="displayUsername"></span>
                <button class="btn btn-logout" onclick="logout()">退出</button>
            </div>
        </div>
    </nav>

    <main class="main-content">
        <div class="container">
            <div class="form-container">
                <h1>用户注册</h1>
                <form id="registerForm" onsubmit="register(event)">
                    <div class="form-group">
                        <label for="username">用户名</label>
                        <input type="text" id="username" placeholder="请输入用户名（至少3个字符）" required>
                    </div>
                    <div class="form-group">
                        <label for="password">密码</label>
                        <input type="password" id="password" placeholder="请输入密码（至少6个字符）" required>
                    </div>
                    <div class="form-group">
                        <label for="confirmPassword">确认密码</label>
                        <input type="password" id="confirmPassword" placeholder="请再次输入密码" required>
                    </div>
                    <button type="submit" class="form-submit">注册</button>
                </form>
                <div class="form-footer">
                    <p>已有账号？<a href="login.html">立即登录</a></p>
                </div>
            </div>
        </div>
    </main>

    <footer class="footer">
        <div class="container">
            <div class="footer-bottom">
                <p>© {datetime.now().year} {company.get('name', '')} 版权所有</p>
                <p><a href="https://beian.miit.gov.cn/" target="_blank">{company.get('icp_number', '')}</a></p>
            </div>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>"""
        
        output_file = self.project_path / 'register.html'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        return 'register.html'
    
    def _generate_other_page(self, page_name: str, config: dict) -> str:
        """生成其他页面（简化版）"""
        company = config.get('company', {})
        wenwen_config = config.get('wenwen_config', {})
        content_type = wenwen_config.get('content_type', '网络表演')
        
        titles = {
            'service-agreement': '服务协议',
            'privacy-policy': '隐私政策',
            'dispute-resolution': '纠纷处理',
            'minor-protection': '未成年保护',
            'recharge-center': '充值中心',
            'admin': '后台管理'
        }
        
        title = titles.get(page_name, page_name)
        
        html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - {company.get('name', '')}</title>
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">
                <img src="logo.png" alt="Logo" class="logo">
            </div>
            <ul class="nav-menu">
                <li><a href="index.html">首页</a></li>
                <li><a href="index.html#performances">{content_type}</a></li>
                <li><a href="service-agreement.html">服务协议</a></li>
                <li><a href="privacy-policy.html">隐私政策</a></li>
                <li><a href="dispute-resolution.html">纠纷处理</a></li>
                <li><a href="minor-protection.html">未成年保护</a></li>
                <li><a href="recharge-center.html">充值中心</a></li>
            </ul>
            <div class="auth-buttons" id="authButtons">
                <a href="login.html" class="btn btn-primary">登录</a>
                <a href="register.html" class="btn btn-secondary">注册</a>
            </div>
            <div class="user-info" id="userInfo" style="display: none;">
                <span id="displayUsername"></span>
                <button class="btn btn-logout" onclick="logout()">退出</button>
            </div>
        </div>
    </nav>

    <main class="main-content">
        <div class="container">
            <div class="content-page">
                <h1>{title}</h1>
                <p>页面内容需要从已完成项目复制。</p>
            </div>
        </div>
    </main>

    <footer class="footer">
        <div class="container">
            <div class="footer-bottom">
                <p>© {datetime.now().year} {company.get('name', '')} 版权所有</p>
                <p><a href="https://beian.miit.gov.cn/" target="_blank">{company.get('icp_number', '')}</a></p>
            </div>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>"""
        
        output_file = self.project_path / f'{page_name}.html'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        return f'{page_name}.html'
    
    def _generate_styles(self, config: dict, output_dir: str) -> None:
        """生成样式文件（需要从模板复制）"""
        # 这里可以从已完成项目复制样式文件
        # 暂时创建占位符
        output_file = self.project_path / 'styles.css'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("/* 样式文件需要从已完成项目复制 */")
    
    def _generate_scripts(self, config: dict, output_dir: str) -> None:
        """生成脚本文件（需要从模板复制）"""
        # 这里可以从已完成项目复制脚本文件
        # 暂时创建占位符
        output_file = self.project_path / 'script.js'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("// 脚本文件需要从已完成项目复制")
    
    def _generate_carousel_theme(self, config: dict, output_dir: str) -> None:
        """生成轮播图主题文件（需要从模板复制）"""
        # 这里可以从已完成项目复制轮播图主题文件
        # 暂时创建占位符
        output_file = self.project_path / 'carousel_theme.css'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("/* 轮播图主题文件需要从已完成项目复制 */")
    
    def _copy_assets(self, output_dir: str) -> None:
        """复制资源文件"""
        # 创建占位符文件
        assets = ['logo.png', 'favicon.ico']
        for asset in assets:
            output_file = self.project_path / asset
            with open(output_file, 'wb') as f:
                f.write(b'')
    
    def _generate_report(self, config: dict, output_dir: str) -> None:
        """生成完成报告"""
        company = config.get('company', {})
        wenwen_config = config.get('wenwen_config', {})
        content_type = wenwen_config.get('content_type', '网络表演')
        
        report = f"""# 网文平台搭建完成报告

**项目名称**：{company.get('name', '')}
**完成日期**：{datetime.now().strftime('%Y年%m月%d日')}
**项目类型**：{content_type}资质申请网站

---

## 完成情况

### 已生成文件
- ✅ {len(self.video_list)} 个表演视频
- ✅ 9个HTML页面
- ✅ 样式文件（styles.css）
- ✅ 脚本文件（script.js）
- ✅ 轮播图主题（carousel_theme.css）
- ✅ logo.png 和 favicon.ico 占位符

### 公司信息
- 公司名称：{company.get('name', '')}
- 备案号：{company.get('icp_number', '')}
- 地址：{company.get('address', '')}
- 电话：{company.get('phone', '')}
- 邮箱：{company.get('email', '')}

### 视频列表
"""
        for i, video in enumerate(self.video_list, 1):
            size_mb = round(video['size'] / (1024 * 1024), 1)
            report += f"{i}. {video['filename']} ({size_mb}MB)\n"

        report += f"""

---

生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
生成器版本：2.0.0（统一项目生成框架）

## 注意事项

1. 样式文件（styles.css）需要从已完成项目复制
2. 脚本文件（script.js）需要从已完成项目复制
3. 轮播图主题（carousel_theme.css）需要从已完成项目复制
4. Logo和Favicon需要替换为实际图片
"""
        
        output_file = self.project_path / '网站搭建完成报告.md'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)
    
    def get_report(self) -> str:
        """获取生成报告"""
        if not self.project_path:
            return "尚未生成项目"
        
        report_path = self.project_path / '网站搭建完成报告.md'
        if report_path.exists():
            with open(report_path, 'r', encoding='utf-8') as f:
                return f.read()
        
        return "报告文件不存在"


# ====================================
# 信息发布平台生成器（重构版）
# ====================================

class InfoPlatformGenerator(BaseGenerator):
    """信息发布平台生成器 - 继承自 BaseGenerator"""
    
    def __init__(self):
        super().__init__()
        self.project_info = {}
    
    def validate_config(self, config: dict) -> bool:
        """验证信息发布平台配置"""
        # 必填字段
        required_fields = ['project_type', 'company', 'info_config']
        for field in required_fields:
            if field not in config:
                print(f"❌ 缺少必填字段: {field}")
                return False
        
        # 验证公司信息
        company = config.get('company', {})
        required_company_fields = ['name', 'icp_number', 'address', 'phone', 'email']
        for field in required_company_fields:
            if field not in company:
                print(f"❌ company 缺少 {field}")
                return False
        
        # 验证数据库配置
        info_config = config.get('info_config', {})
        if 'database' not in info_config:
            print("❌ info_config 缺少 database")
            return False
        
        db_config = info_config['database']
        required_db_fields = ['host', 'name', 'user']
        for field in required_db_fields:
            if field not in db_config:
                print(f"❌ database 缺少 {field}")
                return False
        
        return True
    
    def prepare_resources(self, config: dict) -> None:
        """准备资源文件"""
        print("📦 准备资源文件...")
        # 信息发布平台不需要特殊资源
    
    def generate(self, config: dict, output_dir: str) -> dict:
        """生成信息发布平台项目"""
        print(f"🚀 开始生成信息发布平台项目...")
        
        # 初始化config_manager
        from unified_generator import ConfigManager
        self.config_manager = ConfigManager()
        self.config_manager.config = config
        
        self.project_path = Path(output_dir)
        self.project_path.mkdir(parents=True, exist_ok=True)
        
        result = {
            'files': [],
            'directories': [],
            'errors': []
        }
        
        try:
            # 1. 创建目录结构
            dirs = ['assets/css', 'assets/js', 'includes', 'uploads', 'sessions']
            for dir_name in dirs:
                dir_path = self.project_path / dir_name
                dir_path.mkdir(parents=True, exist_ok=True)
                result['directories'].append(dir_name)
            
            # 2. 生成配置文件
            config_file = self._generate_config_php(config)
            result['files'].append('config.php')
            
            # 3. 生成PHP页面
            pages = ['index', 'list', 'info', 'login', 'register', 'user', 'publish', 'logout', 'about']
            for page in pages:
                page_file = self._generate_php_page(page, config)
                result['files'].append(f'{page}.php')
            
            # 4. 生成函数库
            self._generate_functions_php(config)
            result['files'].append('includes/functions.php')
            
            # 5. 生成数据库SQL
            self._generate_database_sql(config)
            result['files'].append('scticp.sql')
            
            # 6. 复制资源文件
            self._copy_assets(output_dir)
            
            # 7. 生成报告
            self._generate_report(config, result, output_dir)
            
        except Exception as e:
            result['errors'].append(str(e))
            import traceback
            traceback.print_exc()
        
        return result
    
    def _generate_config_php(self, config: dict) -> str:
        """生成配置文件"""
        company = config.get('company', {})
        info_config = config.get('info_config', {})
        db_config = info_config.get('database', {})
        
        php = f"""<?php
/**
 * 数据库配置文件
 * 自动生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
 */

return [
    // 数据库配置
    'db_host' => '{db_config.get('host', 'localhost')}',
    'db_name' => '{db_config.get('name', 'bwicp')}',
    'db_user' => '{db_config.get('user', 'root')}',
    'db_pass' => '{db_config.get('password', '')}',
    'db_charset' => 'utf8mb4',

    // 网站配置
    'site_name' => '{company.get('name', '')}',
    'site_url' => 'http://localhost',
    'site_title' => '{company.get('name', '')} - 信息发布平台',
    'site_keywords' => '信息发布,分类信息',
    'site_description' => '专业信息发布平台',

    // 公司信息
    'company_name' => '{company.get('name', '')}',
    'icp_number' => '{company.get('icp_number', '')}',
    'icp_url' => 'https://beian.miit.gov.cn/',
    'company_address' => '{company.get('address', '')}',
    'company_phone' => '{company.get('phone', '')}',
    'company_email' => '{company.get('email', '')}',

    // 收费配置
    'info_publish_price' => {info_config.get('pricing', {}).get('info_publish_price', 4.98)},
    'info_upgrade_list_price' => {info_config.get('pricing', {}).get('info_upgrade_list_price', 30)},
    'info_upgrade_index_price' => {info_config.get('pricing', {}).get('info_upgrade_index_price', 30)},
    'member_discount_rate' => {info_config.get('pricing', {}).get('member_discount_rate', 0.8)},

    // 分页配置
    'page_size' => {info_config.get('pagination', {}).get('page_size', 20)},

    // 上传配置
    'upload_path' => '/uploads/',
    'max_file_size' => {info_config.get('upload', {}).get('max_file_size', 5 * 1024 * 1024)},
    'allowed_types' => ['jpg', 'jpeg', 'png', 'gif'],
];
?>"""
        
        output_file = self.project_path / 'config.php'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(php)
        
        return 'config.php'
    
    def _generate_php_page(self, page_name: str, config: dict) -> str:
        """生成PHP页面"""
        company = config.get('company', {})
        
        php = f"""<?php
/**
 * {page_name} 页面
 * 自动生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
 */

require_once 'config.php';
require_once 'includes/functions.php';

?>
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{page_name} - {company.get('name', '')}</title>
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
    <p>{page_name}页面 - 需要从已完成项目复制</p>
</body>
</html>"""
        
        output_file = self.project_path / f'{page_name}.php'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(php)
        
        return f'{page_name}.php'
    
    def _generate_functions_php(self, config: dict) -> None:
        """生成函数库"""
        php = """<?php
/**
 * 通用函数库
 */

require_once 'config.php';

function get_db_connection() {
    $config = include 'config.php';
    
    try {
        $conn = new PDO(
            "mysql:host={$config['db_host']};dbname={$config['db_name']};charset={$config['db_charset']}",
            $config['db_user'],
            $config['db_pass']
        );
        $conn->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
        return $conn;
    } catch (PDOException $e) {
        die("数据库连接失败: " . $e->getMessage());
    }
}

function is_logged_in() {
    return isset($_SESSION['user_id']);
}

function get_current_user() {
    return $_SESSION['username'] ?? '';
}

function format_number($num) {
    if ($num >= 10000) {
        return number_format($num / 10000, 1) . '万';
    }
    return number_format($num);
}
?>"""
        
        output_file = self.project_path / 'includes' / 'functions.php'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(php)
    
    def _generate_database_sql(self, config: dict) -> None:
        """生成数据库SQL"""
        info_config = config.get('info_config', {})
        db_config = info_config.get('database', {})
        db_name = db_config.get('name', 'bwicp')
        
        sql = f"""-- 信息发布平台数据库结构
-- 自动生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

CREATE DATABASE IF NOT EXISTS `{db_name}` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `{db_name}`;

-- 用户表
CREATE TABLE IF NOT EXISTS `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `email` varchar(100) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 信息表
CREATE TABLE IF NOT EXISTS `infos` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `title` varchar(200) NOT NULL,
  `content` text NOT NULL,
  `category_id` int(11) DEFAULT NULL,
  `user_id` int(11) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT '0.00',
  `status` tinyint(1) DEFAULT '1',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 分类表
CREATE TABLE IF NOT EXISTS `categories` (
  `catid` int(11) NOT NULL AUTO_INCREMENT,
  `catname` varchar(50) NOT NULL,
  `catorder` int(11) DEFAULT '0',
  PRIMARY KEY (`catid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
"""
        
        output_file = self.project_path / 'scticp.sql'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(sql)
    
    def _copy_assets(self, output_dir: str) -> None:
        """复制资源文件"""
        # 创建占位符文件
        assets = ['logo.png', 'favicon.ico']
        for asset in assets:
            output_file = self.project_path / asset
            with open(output_file, 'wb') as f:
                f.write(b'')
        
        # 创建CSS占位符
        css_file = self.project_path / 'assets' / 'css' / 'style.css'
        with open(css_file, 'w', encoding='utf-8') as f:
            f.write("/* 样式文件需要从已完成项目复制 */")
        
        # 创建JS占位符
        js_file = self.project_path / 'assets' / 'js' / 'main.js'
        with open(js_file, 'w', encoding='utf-8') as f:
            f.write("// 脚本文件需要从已完成项目复制")
    
    def _generate_report(self, config: dict, result: dict, output_dir: str) -> None:
        """生成完成报告"""
        company = config.get('company', '')
        
        report = f"""# 信息发布平台搭建完成报告

**项目名称**：{company.get('name', '')}
**完成日期**：{datetime.now().strftime('%Y年%m月%d日')}
**项目类型**：信息发布平台

---

## 完成情况

### 已生成文件
- ✅ {len(result.get('files', []))} 个PHP文件
- ✅ {len(result.get('directories', []))} 个目录
- ✅ 数据库SQL文件

### 目录结构
"""
        for dir_name in result.get('directories', []):
            report += f"- {dir_name}\n"
        
        report += f"""

### 公司信息
- 公司名称：{company.get('name', '')}
- 备案号：{company.get('icp_number', '')}
- 地址：{company.get('address', '')}
- 电话：{company.get('phone', '')}
- 邮箱：{company.get('email', '')}

---

生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
生成器版本：2.0.0（统一项目生成框架）

## 注意事项

1. PHP文件内容需要从已完成项目复制
2. 样式文件（assets/css/style.css）需要从已完成项目复制
3. 脚本文件（assets/js/main.js）需要从已完成项目复制
4. Logo和Favicon需要替换为实际图片
5. 需要导入数据库SQL文件
"""
        
        output_file = self.project_path / '信息发布平台完成报告.md'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)
    
    def get_report(self) -> str:
        """获取生成报告"""
        if not self.project_path:
            return "尚未生成项目"
        
        report_path = self.project_path / '信息发布平台完成报告.md'
        if report_path.exists():
            with open(report_path, 'r', encoding='utf-8') as f:
                return f.read()
        
        return "报告文件不存在"


# ====================================
# 注册生成器到工厂
# ====================================

GeneratorFactory.register('wenwen', WenWenPlatformGenerator)
GeneratorFactory.register('info', InfoPlatformGenerator)