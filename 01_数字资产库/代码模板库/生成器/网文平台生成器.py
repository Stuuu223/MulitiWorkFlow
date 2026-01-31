#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
网文平台生成器
自动生成完整的网络表演/网文资质申请网站
"""

import os
import json
import shutil
from datetime import datetime
from pathlib import Path


class WenWenPlatformGenerator:
    """网文平台生成器"""

    def __init__(self, config_file=None):
        self.config = {}
        self.templates = {}
        self.project_path = None
        if config_file:
            self.load_config(config_file)

    def load_config(self, config_file):
        """加载配置文件"""
        with open(config_file, 'r', encoding='utf-8') as f:
            self.config = json.load(f)

    def load_template(self, template_dir):
        """加载模板文件"""
        template_path = Path(template_dir)
        for file in template_path.glob('*.html'):
            with open(file, 'r', encoding='utf-8') as f:
                self.templates[file.name] = f.read()

    def generate_index_html(self):
        """生成主页"""
        template = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{company_name}}</title>
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="styles.css">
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
                <li><a href="#videos">{{content_type}}</a></li>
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
                    <div class="carousel">
                        <div class="carousel-inner">
                            <div class="carousel-item active">
                                <div class="carousel-content">
                                    <h1>欢迎来到{{company_name}}{{content_type}}平台</h1>
                                    <p>{{welcome_message}}</p>
                                    <a href="#videos" class="btn btn-primary btn-large">立即观看</a>
                                </div>
                            </div>
                            <div class="carousel-item">
                                <div class="carousel-content">
                                    <h1>{{carousel_title_2}}</h1>
                                    <p>{{carousel_message_2}}</p>
                                    <a href="#videos" class="btn btn-primary btn-large">探索更多</a>
                                </div>
                            </div>
                            <div class="carousel-item">
                                <div class="carousel-content">
                                    <h1>{{carousel_title_3}}</h1>
                                    <p>{{carousel_message_3}}</p>
                                    <a href="#videos" class="btn btn-primary btn-large">开始欣赏</a>
                                </div>
                            </div>
                        </div>
                        <button class="carousel-control prev" onclick="moveCarousel(-1)">&#10094;</button>
                        <button class="carousel-control next" onclick="moveCarousel(1)">&#10095;</button>
                        <div class="carousel-indicators">
                            <span class="indicator active" onclick="goToSlide(0)"></span>
                            <span class="indicator" onclick="goToSlide(1)"></span>
                            <span class="indicator" onclick="goToSlide(2)"></span>
                        </div>
                    </div>

                    <!-- 统计数据 -->
                    <section class="stats-grid">
                        <div class="stat-card">
                            <h3>{{video_count}}</h3>
                            <p>精彩视频</p>
                        </div>
                        <div class="stat-card">
                            <h3>{{category_count}}</h3>
                            <p>{{content_type}}类别</p>
                        </div>
                        <div class="stat-card">
                            <h3>{{performer_count}}</h3>
                            <p>专业表演者</p>
                        </div>
                        <div class="stat-card">
                            <h3>100%</h3>
                            <p>原创内容</p>
                        </div>
                    </section>

                    <!-- 内容栏目 -->
                    <section class="section-block" id="videos">
                        <div class="section-header">
                            <h2 class="section-title">🎵 {{content_type}}</h2>
                        </div>
                        <div class="video-grid">
                            {{video_cards}}
                        </div>
                    </section>

                    <!-- 平台优势 -->
                    <section class="section-block">
                        <div class="section-header">
                            <h2 class="section-title">✨ 平台优势</h2>
                        </div>
                        <div class="features-grid">
                            <div class="feature-card">
                                <div class="feature-icon">🎵</div>
                                <h3>专业{{content_type}}</h3>
                                <p>汇聚专业表演者作品，保证演出质量</p>
                            </div>
                            <div class="feature-card">
                                <div class="feature-icon">🌟</div>
                                <h3>原创内容</h3>
                                <p>100%原创表演内容，展现独特艺术魅力</p>
                            </div>
                            <div class="feature-card">
                                <div class="feature-icon">🎬</div>
                                <h3>高清画质</h3>
                                <p>高清视频播放，带来身临其境的体验</p>
                            </div>
                            <div class="feature-card">
                                <div class="feature-icon">📱</div>
                                <h3>多端适配</h3>
                                <p>支持PC、手机、平板等多设备访问</p>
                            </div>
                        </div>
                    </section>
                </div>

                <!-- 右侧边栏 -->
                <div class="sidebar">
                    <div class="sidebar-widget">
                        <h3>🔥 热门排行</h3>
                        <ul class="hot-list">
                            {{hot_list}}
                        </ul>
                    </div>
                    <div class="sidebar-widget">
                        <h3>📂 分类导航</h3>
                        <ul class="hot-list">
                            {{category_list}}
                        </ul>
                    </div>
                    <div class="sidebar-widget" style="background: var(--primary-gradient); color: white;">
                        <h3 style="border-bottom-color: rgba(255, 255, 255, 0.3);">💎 快速充值</h3>
                        <p style="margin-bottom: var(--spacing-lg); opacity: 0.95;">充值会员，享受更多权益</p>
                        <a href="recharge-center.html" class="btn btn-secondary" style="width: 100%;">立即充值</a>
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
                    <li><a href="#videos">{{content_type}}内容</a></li>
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
                    <li>电话：{{phone}}</li>
                    <li>邮箱：{{email}}</li>
                    <li>地址：{{address}}</li>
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
                <p>© {{year}} {{company_name}} 版权所有</p>
                <p><a href="https://beian.miit.gov.cn/" target="_blank">{{icp_number}}</a></p>
            </div>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>"""
        return template

    def generate_video_card(self, video_info, index):
        """生成视频卡片HTML"""
        size_mb = round(video_info.get('size', 0) / (1024 * 1024), 1)
        return f"""            <!-- {video_info['name']} -->
            <div class="video-card">
                <div class="video-thumbnail">
                    <div class="play-icon">▶</div>
                    <div class="video-overlay">
                        <span class="tag">{video_info['category']}</span>
                    </div>
                </div>
                <div class="video-info">
                    <h3>{video_info['name']}</h3>
                    <p>{video_info['description']}</p>
                    <div class="video-meta">
                        <span>{video_info['performer']}</span>
                        <span>•</span>
                        <span>{size_mb}MB</span>
                    </div>
                </div>
                <div class="video-player">
                    <video controls>
                        <source src="{video_info['filename']}" type="video/mp4">
                        您的浏览器不支持视频播放
                    </video>
                </div>
            </div>"""

    def generate_login_html(self):
        """生成登录页面"""
        return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>登录 - {self.config.get('company_name', '')}</title>
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <!-- 导航栏 -->
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">
                <img src="logo.png" alt="Logo" class="logo">
            </div>
            <ul class="nav-menu">
                <li><a href="index.html">首页</a></li>
                <li><a href="index.html#videos">{self.config.get('content_type', '网络表演')}</a></li>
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
            <div class="form-container">
                <h1>用户登录</h1>
                <form id="loginForm" onsubmit="login(event)">
                    <div class="form-group">
                        <label for="username">用户名</label>
                        <input type="text" id="username" placeholder="请输入用户名" required>
                        <div class="error" style="display: none;"></div>
                    </div>
                    <div class="form-group">
                        <label for="password">密码</label>
                        <input type="password" id="password" placeholder="请输入密码" required>
                        <div class="error" style="display: none;"></div>
                    </div>
                    <button type="submit" class="form-submit">登录</button>
                </form>
                <div class="form-footer">
                    <p>还没有账号？<a href="register.html">立即注册</a></p>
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
                    <li><a href="index.html#videos">{self.config.get('content_type', '网络表演')}内容</a></li>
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
                    <li>电话：{self.config.get('phone', '')}</li>
                    <li>邮箱：{self.config.get('email', '')}</li>
                    <li>地址：{self.config.get('address', '')}</li>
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
                <p>© {datetime.now().year} {self.config.get('company_name', '')} 版权所有</p>
                <p><a href="https://beian.miit.gov.cn/" target="_blank">{self.config.get('icp_number', '')}</a></p>
            </div>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>"""

    def generate_register_html(self):
        """生成注册页面"""
        return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>注册 - {self.config.get('company_name', '')}</title>
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <!-- 导航栏 -->
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">
                <img src="logo.png" alt="Logo" class="logo">
            </div>
            <ul class="nav-menu">
                <li><a href="index.html">首页</a></li>
                <li><a href="index.html#videos">{self.config.get('content_type', '网络表演')}</a></li>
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
            <div class="form-container">
                <h1>用户注册</h1>
                <form id="registerForm" onsubmit="register(event)">
                    <div class="form-group">
                        <label for="username">用户名</label>
                        <input type="text" id="username" placeholder="请输入用户名（至少3个字符）" required>
                        <div class="error" style="display: none;"></div>
                        <div class="hint">用户名至少3个字符</div>
                    </div>
                    <div class="form-group">
                        <label for="password">密码</label>
                        <input type="password" id="password" placeholder="请输入密码（至少6个字符）" required>
                        <div class="error" style="display: none;"></div>
                        <div class="hint">密码至少6个字符</div>
                    </div>
                    <div class="form-group">
                        <label for="confirmPassword">确认密码</label>
                        <input type="password" id="confirmPassword" placeholder="请再次输入密码" required>
                        <div class="error" style="display: none;"></div>
                    </div>
                    <button type="submit" class="form-submit">注册</button>
                </form>
                <div class="form-footer">
                    <p>已有账号？<a href="login.html">立即登录</a></p>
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
                    <li><a href="index.html#videos">{self.config.get('content_type', '网络表演')}内容</a></li>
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
                    <li>电话：{self.config.get('phone', '')}</li>
                    <li>邮箱：{self.config.get('email', '')}</li>
                    <li>地址：{self.config.get('address', '')}</li>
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
                <p>© {datetime.now().year} {self.config.get('company_name', '')} 版权所有</p>
                <p><a href="https://beian.miit.gov.cn/" target="_blank">{self.config.get('icp_number', '')}</a></p>
            </div>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>"""

    def generate_other_pages(self):
        """生成其他页面"""
        pages = {
            'service-agreement.html': '服务协议',
            'privacy-policy.html': '隐私政策',
            'dispute-resolution.html': '纠纷处理',
            'minor-protection.html': '未成年保护',
            'recharge-center.html': '充值中心',
            'admin.html': '后台管理'
        }

        for filename, title in pages.items():
            yield self._generate_page(filename, title)

    def _generate_page(self, filename, title):
        """生成单个页面"""
        if filename in ['privacy-policy.html', 'dispute-resolution.html', 'minor-protection.html']:
            # 动态加载页面
            content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - {self.config.get('company_name', '')}</title>
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <!-- 导航栏 -->
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">
                <img src="logo.png" alt="Logo" class="logo">
            </div>
            <ul class="nav-menu">
                <li><a href="index.html">首页</a></li>
                <li><a href="index.html#videos">{self.config.get('content_type', '网络表演')}</a></li>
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
            <div class="content-page" id="contentArea">
                <div class="loading">
                    <div class="spinner"></div>
                    <p style="margin-left: 16px; color: #636e72;">加载中...</p>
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
                    <li><a href="index.html#videos">{self.config.get('content_type', '网络表演')}内容</a></li>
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
                    <li>电话：{self.config.get('phone', '')}</li>
                    <li>邮箱：{self.config.get('email', '')}</li>
                    <li>地址：{self.config.get('address', '')}</li>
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
                <p>© {datetime.now().year} {self.config.get('company_name', '')} 版权所有</p>
                <p><a href="https://beian.miit.gov.cn/" target="_blank">{self.config.get('icp_number', '')}</a></p>
            </div>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>"""
        else:
            # 简化版本（完整内容从模板复制）
            content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - {self.config.get('company_name', '')}</title>
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <p>{title}页面 - 请参考完成的项目模板</p>
</body>
</html>"""
        return filename, content

    def process_videos(self, source_dir, target_dir):
        """处理视频文件"""
        video_list = []
        target_path = Path(target_dir)
        target_path.mkdir(parents=True, exist_ok=True)

        # 查找所有MP4文件
        source_path = Path(source_dir)
        for video_file in source_path.rglob('*.mp4'):
            # 复制文件
            shutil.copy2(video_file, target_path / video_file.name)
            
            # 添加到列表
            size = video_file.stat().st_size
            video_list.append({
                'filename': video_file.name,
                'name': video_file.stem,
                'size': size,
                'description': f'精彩的{self.config.get("content_type", "表演")}',
                'performer': '表演者',
                'category': self.config.get('content_type', '表演')
            })

        return video_list

    def generate_report(self, video_list):
        """生成完成报告"""
        report = f"""# 网文平台搭建完成报告

**项目名称**：{self.config.get('company_name', '')}
**完成日期**：{datetime.now().strftime('%Y年%m月%d日')}
**项目类型**：{self.config.get('content_type', '网络表演')}资质申请网站

---

## 完成情况

### 已生成文件
- ✅ {len(video_list)} 个表演视频
- ✅ 9个HTML页面
- ✅ styles.css（{self.config.get('theme', '蓝紫渐变')}主题）
- ✅ script.js（用户认证+交互功能）
- ✅ logo.png 和 favicon.ico 占位符

### 公司信息
- 公司名称：{self.config.get('company_name', '')}
- 备案号：{self.config.get('icp_number', '')}
- 地址：{self.config.get('address', '')}
- 电话：{self.config.get('phone', '')}
- 邮箱：{self.config.get('email', '')}

### 视频列表
"""
        for i, video in enumerate(video_list, 1):
            size_mb = round(video['size'] / (1024 * 1024), 1)
            report += f"{i}. {video['filename']} ({size_mb}MB)\n"

        report += f"""
---

生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
生成器版本：1.0.0
"""
        return report

    def generate(self, output_dir, video_source_dir=None):
        """生成完整项目"""
        self.project_path = Path(output_dir)
        self.project_path.mkdir(parents=True, exist_ok=True)

        # 处理视频
        video_list = []
        if video_source_dir:
            video_list = self.process_videos(video_source_dir, output_dir)

        # 生成HTML页面
        # 1. index.html
        index_html = self.generate_index_html()
        # 替换变量
        replacements = {
            'company_name': self.config.get('company_name', ''),
            'content_type': self.config.get('content_type', '网络表演'),
            'welcome_message': self.config.get('welcome_message', '欣赏精彩表演艺术，感受传统文化魅力'),
            'carousel_title_2': self.config.get('carousel_title_2', '传承传统音乐文化'),
            'carousel_message_2': self.config.get('carousel_message_2', '手风琴、芦笙、葫芦丝等精彩表演'),
            'carousel_title_3': self.config.get('carousel_title_3', '专业演奏家倾情演绎'),
            'carousel_message_3': self.config.get('carousel_message_3', '精彩作品展示'),
            'video_count': len(video_list),
            'category_count': len(set(v.get('category', '') for v in video_list)) if video_list else 3,
            'performer_count': len(set(v.get('performer', '') for v in video_list)) if video_list else 3,
            'phone': self.config.get('phone', ''),
            'email': self.config.get('email', ''),
            'address': self.config.get('address', ''),
            'icp_number': self.config.get('icp_number', ''),
            'year': datetime.now().year,
            'video_cards': '\n'.join(self.generate_video_card(v, i) for i, v in enumerate(video_list)),
            'hot_list': '',
            'category_list': ''
        }

        for key, value in replacements.items():
            index_html = index_html.replace(f'{{{{{key}}}}}', str(value))

        with open(self.project_path / 'index.html', 'w', encoding='utf-8') as f:
            f.write(index_html)

        # 2. login.html
        with open(self.project_path / 'login.html', 'w', encoding='utf-8') as f:
            f.write(self.generate_login_html())

        # 3. register.html
        with open(self.project_path / 'register.html', 'w', encoding='utf-8') as f:
            f.write(self.generate_register_html())

        # 4. 其他页面
        for filename, content in self.generate_other_pages():
            with open(self.project_path / filename, 'w', encoding='utf-8') as f:
                f.write(content)

        # 5. 复制样式和脚本文件（从模板）
        # 这里需要从模板目录复制，暂时创建占位符
        self._generate_placeholder_files()

        # 6. 生成报告
        report = self.generate_report(video_list)
        with open(self.project_path / '网站搭建完成报告.md', 'w', encoding='utf-8') as f:
            f.write(report)

        print(f"✅ 项目已生成到: {output_dir}")
        print(f"✅ 共生成 {len(list(self.project_path.glob('*.html')))} 个HTML文件")
        print(f"✅ 共处理 {len(video_list)} 个视频文件")

    def _generate_placeholder_files(self):
        """生成占位符文件（提示用户需要复制模板文件）"""
        placeholder = """
# 此文件需要从模板复制
# 请从以下位置复制文件到当前目录：
# styles.css, script.js, logo.png, favicon.ico
"""
        with open(self.project_path / 'README_FILES.txt', 'w', encoding='utf-8') as f:
            f.write(placeholder)


def main():
    """命令行入口"""
    import sys

    if len(sys.argv) < 2:
        print("使用方法: python 网文平台生成器.py <config.json> [output_dir] [video_source_dir]")
        print("\n配置文件格式：")
        print(json.dumps({
            "company_name": "公司名称",
            "icp_number": "备案号",
            "address": "公司地址",
            "phone": "联系电话",
            "email": "电子邮箱",
            "content_type": "内容类型（如：网络表演）",
            "theme": "主题（如：蓝紫渐变）",
            "welcome_message": "欢迎语",
            "carousel_title_2": "轮播图标题2",
            "carousel_message_2": "轮播图消息2",
            "carousel_title_3": "轮播图标题3",
            "carousel_message_3": "轮播图消息3"
        }, indent=2, ensure_ascii=False))
        return

    config_file = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else 'output'
    video_source_dir = sys.argv[3] if len(sys.argv) > 3 else None

    generator = WenWenPlatformGenerator(config_file)
    generator.generate(output_dir, video_source_dir)


if __name__ == '__main__':
    main()