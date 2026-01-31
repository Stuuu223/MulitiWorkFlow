#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
信息发布平台生成器
基于MySQL数据库结构自动生成信息发布平台（PHP+MySQL）
"""

import os
import json
from datetime import datetime
from pathlib import Path


class InfoPlatformGenerator:
    """信息发布平台生成器"""

    def __init__(self, config_file=None):
        self.config = {}
        self.project_path = None
        if config_file:
            self.load_config(config_file)

    def load_config(self, config_file):
        """加载配置文件"""
        with open(config_file, 'r', encoding='utf-8') as f:
            self.config = json.load(f)

    def generate_config_php(self):
        """生成数据库配置文件"""
        return f"""<?php
/**
 * 数据库配置文件
 * 自动生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
 */

return [
    // 数据库配置
    'db_host' => '{self.config.get('db_host', 'localhost')}',
    'db_name' => '{self.config.get('db_name', 'bwicp')}',
    'db_user' => '{self.config.get('db_user', 'root')}',
    'db_pass' => '{self.config.get('db_pass', '')}',
    'db_charset' => 'utf8mb4',

    // 网站配置
    'site_name' => '{self.config.get('site_name', '信息发布平台')}',
    'site_url' => '{self.config.get('site_url', 'http://localhost')}',
    'site_title' => '{self.config.get('site_title', '信息发布平台')}',
    'site_keywords' => '{self.config.get('site_keywords', '信息发布,分类信息')}',
    'site_description' => '{self.config.get('site_description', '专业信息发布平台')}',

    // 公司信息
    'company_name' => '{self.config.get('company_name', '')}',
    'icp_number' => '{self.config.get('icp_number', '')}',
    'icp_url' => 'https://beian.miit.gov.cn/',
    'company_address' => '{self.config.get('address', '')}',
    'company_phone' => '{self.config.get('phone', '')}',
    'company_email' => '{self.config.get('email', '')}',

    // 收费配置
    'info_publish_price' => {self.config.get('info_publish_price', 4.98)},
    'info_upgrade_list_price' => {self.config.get('info_upgrade_list_price', 30)},
    'info_upgrade_index_price' => {self.config.get('info_upgrade_index_price', 30)},
    'member_discount_rate' => {self.config.get('member_discount_rate', 0.8)},

    // 分页配置
    'page_size' => {self.config.get('page_size', 20)},

    // 上传配置
    'upload_path' => '/uploads/',
    'max_file_size' => {self.config.get('max_file_size', 5 * 1024 * 1024)},
    'allowed_types' => ['jpg', 'jpeg', 'png', 'gif'],
];
?>"""

    def generate_index_php(self):
        """生成主页"""
        return f"""<?php
/**
 * 主页
 * {self.config.get('site_name', '信息发布平台')}
 */

require_once 'config.php';
require_once 'includes/functions.php';

// 获取最新信息
$latest_infos = get_latest_infos($config['page_size']);

// 获取分类
$categories = get_categories();

// 获取统计数据
$stats = [
    'info_count' => get_info_count(),
    'user_count' => get_user_count(),
    'category_count' => count($categories),
];

// 获取公告
$announces = get_announces(5);
?>
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?php echo $config['site_title']; ?></title>
    <meta name="keywords" content="<?php echo $config['site_keywords']; ?>">
    <meta name="description" content="<?php echo $config['site_description']; ?>">
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
    <!-- 导航栏 -->
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">
                <a href="index.php">
                    <img src="logo.png" alt="<?php echo $config['site_name']; ?>" class="logo">
                </a>
            </div>
            <ul class="nav-menu">
                <li><a href="index.php" class="active">首页</a></li>
                <li><a href="list.php">分类信息</a></li>
                <li><a href="publish.php">发布信息</a></li>
                <li><a href="about.php?type=pingtaijianjie">关于我们</a></li>
                <li><a href="about.php?type=contactus">联系方式</a></li>
            </ul>
            <div class="auth-buttons" id="authButtons">
                <?php if (is_logged_in()): ?>
                    <a href="user.php" class="btn btn-secondary"><?php echo get_current_user(); ?></a>
                    <a href="logout.php" class="btn btn-primary">退出</a>
                <?php else: ?>
                    <a href="login.php" class="btn btn-primary">登录</a>
                    <a href="register.php" class="btn btn-secondary">注册</a>
                <?php endif; ?>
            </div>
        </div>
    </nav>

    <!-- 主内容区 -->
    <main class="main-content">
        <div class="container">
            <div class="content-layout">
                <!-- 左侧主要内容 -->
                <div class="main-column">
                    <!-- Hero Banner -->
                    <div class="hero-banner">
                        <div class="hero-content">
                            <h1>发现优质信息 连接美好生活</h1>
                            <p>一站式信息发布平台，海量分类信息等你探索</p>
                            <div class="hero-actions">
                                <a href="publish.php" class="btn btn-primary btn-large">发布信息</a>
                                <a href="list.php" class="btn btn-secondary btn-large">浏览信息</a>
                            </div>
                        </div>
                        <div class="hero-stats">
                            <div class="stat-card">
                                <div class="stat-value"><?php echo format_number($stats['info_count']); ?></div>
                                <div class="stat-label">信息总数</div>
                            </div>
                            <div class="stat-card">
                                <div class="stat-value"><?php echo format_number($stats['user_count']); ?></div>
                                <div class="stat-label">用户数量</div>
                            </div>
                            <div class="stat-card">
                                <div class="stat-value"><?php echo $stats['category_count']; ?></div>
                                <div class="stat-label">分类数量</div>
                            </div>
                        </div>
                    </div>

                    <!-- 公告栏 -->
                    <?php if (!empty($announces)): ?>
                    <div class="announce-bar">
                        <span class="announce-icon">📢</span>
                        <div class="announce-list">
                            <?php foreach ($announces as $announce): ?>
                            <a href="about.php?type=announce&id=<?php echo $announce['id']; ?>" class="announce-item">
                                <?php echo htmlspecialchars($announce['title']); ?>
                            </a>
                            <?php endforeach; ?>
                        </div>
                    </div>
                    <?php endif; ?>

                    <!-- 分类快捷导航 -->
                    <section class="section-block">
                        <div class="section-header">
                            <h2 class="section-title">📂 分类导航</h2>
                        </div>
                        <div class="category-grid">
                            <?php foreach (array_slice($categories, 0, 8) as $category): ?>
                            <a href="list.php?catid=<?php echo $category['catid']; ?>" class="category-card">
                                <div class="category-icon">
                                    <?php echo get_category_icon($category['catid']); ?>
                                </div>
                                <div class="category-info">
                                    <h3><?php echo htmlspecialchars($category['catname']); ?></h3>
                                    <p><?php echo get_category_count($category['catid']); ?> 条信息</p>
                                </div>
                            </a>
                            <?php endforeach; ?>
                        </div>
                    </section>

                    <!-- 最新信息 -->
                    <section class="section-block">
                        <div class="section-header">
                            <h2 class="section-title">📰 最新信息</h2>
                            <a href="list.php" class="view-more">查看更多 &raquo;</a>
                        </div>
                        <div class="info-grid">
                            <?php foreach ($latest_infos as $info): ?>
                            <a href="info.php?id=<?php echo $info['id']; ?>" class="info-card">
                                <div class="info-image">
                                    <?php if (!empty($info['img_path'])): ?>
                                    <img src="<?php echo htmlspecialchars($info['img_path']); ?>" alt="<?php echo htmlspecialchars($info['title']); ?>">
                                    <?php else: ?>
                                    <div class="image-placeholder">暂无图片</div>
                                    <?php endif; ?>
                                    <?php if ($info['ifred'] == 1 || $info['ifbold'] == 1): ?>
                                    <div class="info-badge">
                                        <?php if ($info['ifred'] == 1): ?><span class="badge-red">置顶</span><?php endif; ?>
                                        <?php if ($info['ifbold'] == 1): ?><span class="badge-bold">加粗</span><?php endif; ?>
                                    </div>
                                    <?php endif; ?>
                                </div>
                                <div class="info-content">
                                    <h3 class="info-title">
                                        <?php echo htmlspecialchars($info['title']); ?>
                                    </h3>
                                    <p class="info-desc">
                                        <?php echo mb_substr(strip_tags($info['content']), 0, 80); ?>...
                                    </p>
                                    <div class="info-meta">
                                        <span class="meta-category"><?php echo htmlspecialchars($info['catname']); ?></span>
                                        <span class="meta-divider">•</span>
                                        <span class="meta-time"><?php echo time_ago($info['begintime']); ?></span>
                                        <span class="meta-divider">•</span>
                                        <span class="meta-views"><?php echo format_number($info['hit']); ?> 浏览</span>
                                    </div>
                                    <?php if (!empty($info['price'])): ?>
                                    <div class="info-price">¥<?php echo number_format($info['price'], 2); ?></div>
                                    <?php endif; ?>
                                </div>
                            </a>
                            <?php endforeach; ?>
                        </div>
                    </section>
                </div>

                <!-- 右侧边栏 -->
                <div class="sidebar">
                    <!-- 热门信息 -->
                    <div class="sidebar-widget">
                        <h3>🔥 热门信息</h3>
                        <ul class="hot-list">
                            <?php
                            $hot_infos = get_hot_infos(6);
                            foreach ($hot_infos as $index => $info):
                            ?>
                            <li class="hot-list-item">
                                <span class="rank-badge rank-<?php echo $index + 1; ?>"><?php echo $index + 1; ?></span>
                                <div class="hot-list-info">
                                    <h4><a href="info.php?id=<?php echo $info['id']; ?>"><?php echo htmlspecialchars($info['title']); ?></a></h4>
                                    <span><?php echo htmlspecialchars($info['catname']); ?> • <?php echo format_number($info['hit']); ?> 浏览</span>
                                </div>
                            </li>
                            <?php endforeach; ?>
                        </ul>
                    </div>

                    <!-- 全部分类 -->
                    <div class="sidebar-widget">
                        <h3>📂 全部分类</h3>
                        <ul class="category-list">
                            <?php foreach ($categories as $category): ?>
                            <li>
                                <a href="list.php?catid=<?php echo $category['catid']; ?>">
                                    <?php echo htmlspecialchars($category['catname']); ?>
                                    <span>(<?php echo get_category_count($category['catid']); ?>)</span>
                                </a>
                            </li>
                            <?php endforeach; ?>
                        </ul>
                    </div>

                    <!-- 快速发布 -->
                    <div class="sidebar-widget" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;">
                        <h3 style="border-bottom-color: rgba(255, 255, 255, 0.3);">✍️ 快速发布</h3>
                        <p style="margin-bottom: 16px; opacity: 0.95;">发布您的信息，让更多人看到</p>
                        <a href="publish.php" class="btn btn-secondary" style="width: 100%;">立即发布</a>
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
                    <li><a href="about.php?type=pingtaijianjie">平台简介</a></li>
                    <li><a href="about.php?type=service">服务说明</a></li>
                    <li><a href="about.php?type=contactus">联系方式</a></li>
                </ul>
            </div>
            <div class="footer-section">
                <h3>帮助中心</h3>
                <ul>
                    <li><a href="about.php?type=agreement">服务协议</a></li>
                    <li><a href="about.php?type=privacy">隐私政策</a></li>
                    <li><a href="about.php?type=dispute">纠纷处理</a></li>
                </ul>
            </div>
            <div class="footer-section">
                <h3>公司信息</h3>
                <ul>
                    <li><?php echo htmlspecialchars($config['company_name']); ?></li>
                    <li><?php echo htmlspecialchars($config['company_phone']); ?></li>
                    <li><?php echo htmlspecialchars($config['company_email']); ?></li>
                </ul>
            </div>
            <div class="footer-bottom">
                <p>© <?php echo date('Y'); ?> <?php echo htmlspecialchars($config['company_name']); ?> 版权所有</p>
                <p><a href="<?php echo $config['icp_url']; ?>" target="_blank"><?php echo htmlspecialchars($config['icp_number']); ?></a></p>
            </div>
        </div>
    </footer>

    <script src="assets/js/main.js"></script>
</body>
</html>"""

    def generate_list_php(self):
        """生成列表页"""
        return """<?php
/**
 * 分类列表页
 */

require_once 'config.php';
require_once 'includes/functions.php';

// 获取分类ID
$catid = isset($_GET['catid']) ? intval($_GET['catid']) : 0;

// 获取页码
$page = isset($_GET['page']) ? max(1, intval($_GET['page'])) : 1;

// 获取分类信息
$category = get_category($catid);

// 获取信息列表
$infos = get_infos_by_category($catid, $page, $config['page_size']);

// 获取总数
$total = get_category_count($catid);

// 计算总页数
$total_pages = ceil($total / $config['page_size']);

// 获取地区列表
$areas = get_areas();
?>
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?php echo $category ? htmlspecialchars($category['catname']) . ' - ' : ''; ?><?php echo $config['site_title']; ?></title>
    <meta name="keywords" content="<?php echo $config['site_keywords']; ?>">
    <meta name="description" content="<?php echo $config['site_description']; ?>">
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
    <!-- 导航栏 -->
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">
                <a href="index.php">
                    <img src="logo.png" alt="<?php echo $config['site_name']; ?>" class="logo">
                </a>
            </div>
            <ul class="nav-menu">
                <li><a href="index.php">首页</a></li>
                <li><a href="list.php" class="active">分类信息</a></li>
                <li><a href="publish.php">发布信息</a></li>
                <li><a href="about.php?type=pingtaijianjie">关于我们</a></li>
                <li><a href="about.php?type=contactus">联系方式</a></li>
            </ul>
            <div class="auth-buttons" id="authButtons">
                <?php if (is_logged_in()): ?>
                    <a href="user.php" class="btn btn-secondary"><?php echo get_current_user(); ?></a>
                    <a href="logout.php" class="btn btn-primary">退出</a>
                <?php else: ?>
                    <a href="login.php" class="btn btn-primary">登录</a>
                    <a href="register.php" class="btn btn-secondary">注册</a>
                <?php endif; ?>
            </div>
        </div>
    </nav>

    <!-- 主内容区 -->
    <main class="main-content">
        <div class="container">
            <div class="breadcrumb">
                <a href="index.php">首页</a>
                <span>›</span>
                <?php if ($category): ?>
                <span><?php echo htmlspecialchars($category['catname']); ?></span>
                <?php else: ?>
                <span>全部分类</span>
                <?php endif; ?>
            </div>

            <div class="page-header">
                <h1><?php echo $category ? htmlspecialchars($category['catname']) : '全部分类'; ?></h1>
                <div class="page-stats">共 <?php echo format_number($total); ?> 条信息</div>
            </div>

            <!-- 筛选栏 -->
            <div class="filter-bar">
                <div class="filter-section">
                    <span class="filter-label">地区：</span>
                    <div class="filter-options">
                        <a href="<?php echo build_url(['catid' => $catid, 'areaid' => 0]); ?>" class="filter-option <?php echo !isset($_GET['areaid']) || $_GET['areaid'] == 0 ? 'active' : ''; ?>">全部</a>
                        <?php foreach ($areas as $area): ?>
                        <a href="<?php echo build_url(['catid' => $catid, 'areaid' => $area['areaid']]); ?>" class="filter-option <?php echo isset($_GET['areaid']) && $_GET['areaid'] == $area['areaid'] ? 'active' : ''; ?>"><?php echo htmlspecialchars($area['areaname']); ?></a>
                        <?php endforeach; ?>
                    </div>
                </div>
            </div>

            <!-- 信息列表 -->
            <div class="info-grid">
                <?php foreach ($infos as $info): ?>
                <a href="info.php?id=<?php echo $info['id']; ?>" class="info-card">
                    <div class="info-image">
                        <?php if (!empty($info['img_path'])): ?>
                        <img src="<?php echo htmlspecialchars($info['img_path']); ?>" alt="<?php echo htmlspecialchars($info['title']); ?>">
                        <?php else: ?>
                        <div class="image-placeholder">暂无图片</div>
                        <?php endif; ?>
                        <?php if ($info['ifred'] == 1 || $info['ifbold'] == 1): ?>
                        <div class="info-badge">
                            <?php if ($info['ifred'] == 1): ?><span class="badge-red">置顶</span><?php endif; ?>
                            <?php if ($info['ifbold'] == 1): ?><span class="badge-bold">加粗</span><?php endif; ?>
                        </div>
                        <?php endif; ?>
                    </div>
                    <div class="info-content">
                        <h3 class="info-title"><?php echo htmlspecialchars($info['title']); ?></h3>
                        <p class="info-desc"><?php echo mb_substr(strip_tags($info['content']), 0, 80); ?>...</p>
                        <div class="info-meta">
                            <span class="meta-category"><?php echo htmlspecialchars($info['catname']); ?></span>
                            <span class="meta-divider">•</span>
                            <span class="meta-time"><?php echo time_ago($info['begintime']); ?></span>
                            <span class="meta-divider">•</span>
                            <span class="meta-views"><?php echo format_number($info['hit']); ?> 浏览</span>
                        </div>
                        <?php if (!empty($info['price'])): ?>
                        <div class="info-price">¥<?php echo number_format($info['price'], 2); ?></div>
                        <?php endif; ?>
                    </div>
                </a>
                <?php endforeach; ?>
            </div>

            <!-- 分页 -->
            <?php if ($total_pages > 1): ?>
            <div class="pagination">
                <?php if ($page > 1): ?>
                <a href="<?php echo build_url(['catid' => $catid, 'page' => $page - 1]); ?>" class="page-link">上一页</a>
                <?php endif; ?>

                <?php
                $start = max(1, $page - 2);
                $end = min($total_pages, $page + 2);
                for ($i = $start; $i <= $end; $i++):
                ?>
                <a href="<?php echo build_url(['catid' => $catid, 'page' => $i]); ?>" class="page-link <?php echo $i == $page ? 'active' : ''; ?>"><?php echo $i; ?></a>
                <?php endfor; ?>

                <?php if ($page < $total_pages): ?>
                <a href="<?php echo build_url(['catid' => $catid, 'page' => $page + 1]); ?>" class="page-link">下一页</a>
                <?php endif; ?>
            </div>
            <?php endif; ?>
        </div>
    </main>

    <!-- 页脚 -->
    <footer class="footer">
        <div class="container">
            <div class="footer-section">
                <h3>关于我们</h3>
                <ul>
                    <li><a href="about.php?type=pingtaijianjie">平台简介</a></li>
                    <li><a href="about.php?type=service">服务说明</a></li>
                    <li><a href="about.php?type=contactus">联系方式</a></li>
                </ul>
            </div>
            <div class="footer-section">
                <h3>帮助中心</h3>
                <ul>
                    <li><a href="about.php?type=agreement">服务协议</a></li>
                    <li><a href="about.php?type=privacy">隐私政策</a></li>
                    <li><a href="about.php?type=dispute">纠纷处理</a></li>
                </ul>
            </div>
            <div class="footer-section">
                <h3>公司信息</h3>
                <ul>
                    <li><?php echo htmlspecialchars($config['company_name']); ?></li>
                    <li><?php echo htmlspecialchars($config['company_phone']); ?></li>
                    <li><?php echo htmlspecialchars($config['company_email']); ?></li>
                </ul>
            </div>
            <div class="footer-bottom">
                <p>© <?php echo date('Y'); ?> <?php echo htmlspecialchars($config['company_name']); ?> 版权所有</p>
                <p><a href="<?php echo $config['icp_url']; ?>" target="_blank"><?php echo htmlspecialchars($config['icp_number']); ?></a></p>
            </div>
        </div>
    </footer>

    <script src="assets/js/main.js"></script>
</body>
</html>"""

    def generate_info_php(self):
        """生成详情页"""
        return """<?php
/**
 * 信息详情页
 */

require_once 'config.php';
require_once 'includes/functions.php';

// 获取信息ID
$id = isset($_GET['id']) ? intval($_GET['id']) : 0;

// 获取信息详情
$info = get_info($id);

if (!$info) {
    header('Location: index.php');
    exit;
}

// 增加浏览量
increase_hit($id);

// 获取发布者信息
$publisher = get_member($info['userid']);

// 获取信息图片
$images = get_info_images($id);

// 获取评论
$comments = get_comments($id);

// 获取相关信息
$related_infos = get_related_infos($info['catid'], $id, 4);
?>
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?php echo htmlspecialchars($info['title']); ?> - <?php echo $config['site_title']; ?></title>
    <meta name="keywords" content="<?php echo htmlspecialchars($info['title']); ?>">
    <meta name="description" content="<?php echo mb_substr(strip_tags($info['content']), 0, 160); ?>">
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
    <!-- 导航栏 -->
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">
                <a href="index.php">
                    <img src="logo.png" alt="<?php echo $config['site_name']; ?>" class="logo">
                </a>
            </div>
            <ul class="nav-menu">
                <li><a href="index.php">首页</a></li>
                <li><a href="list.php">分类信息</a></li>
                <li><a href="publish.php">发布信息</a></li>
                <li><a href="about.php?type=pingtaijianjie">关于我们</a></li>
                <li><a href="about.php?type=contactus">联系方式</a></li>
            </ul>
            <div class="auth-buttons" id="authButtons">
                <?php if (is_logged_in()): ?>
                    <a href="user.php" class="btn btn-secondary"><?php echo get_current_user(); ?></a>
                    <a href="logout.php" class="btn btn-primary">退出</a>
                <?php else: ?>
                    <a href="login.php" class="btn btn-primary">登录</a>
                    <a href="register.php" class="btn btn-secondary">注册</a>
                <?php endif; ?>
            </div>
        </div>
    </nav>

    <!-- 主内容区 -->
    <main class="main-content">
        <div class="container">
            <div class="breadcrumb">
                <a href="index.php">首页</a>
                <span>›</span>
                <a href="list.php?catid=<?php echo $info['catid']; ?>"><?php echo htmlspecialchars($info['catname']); ?></a>
                <span>›</span>
                <span>详情</span>
            </div>

            <div class="info-detail">
                <div class="detail-header">
                    <h1><?php echo htmlspecialchars($info['title']); ?></h1>
                    <div class="detail-meta">
                        <span class="meta-item">
                            <span class="meta-label">分类：</span>
                            <a href="list.php?catid=<?php echo $info['catid']; ?>"><?php echo htmlspecialchars($info['catname']); ?></a>
                        </span>
                        <span class="meta-item">
                            <span class="meta-label">发布时间：</span>
                            <?php echo date('Y-m-d H:i', strtotime($info['begintime'])); ?>
                        </span>
                        <span class="meta-item">
                            <span class="meta-label">浏览：</span>
                            <?php echo format_number($info['hit']); ?>
                        </span>
                        <?php if (!empty($info['price'])): ?>
                        <span class="meta-item">
                            <span class="meta-label">价格：</span>
                            <span class="detail-price">¥<?php echo number_format($info['price'], 2); ?></span>
                        </span>
                        <?php endif; ?>
                    </div>
                </div>

                <div class="detail-content-layout">
                    <!-- 左侧主要内容 -->
                    <div class="detail-main">
                        <!-- 信息内容 -->
                        <div class="detail-body">
                            <?php echo $info['content']; ?>
                        </div>

                        <!-- 图片展示 -->
                        <?php if (!empty($images)): ?>
                        <div class="detail-images">
                            <h3>图片展示</h3>
                            <div class="image-gallery">
                                <?php foreach ($images as $image): ?>
                                <div class="gallery-item">
                                    <img src="<?php echo htmlspecialchars($image['path']); ?>" alt="图片" onclick="showImageModal(this.src)">
                                </div>
                                <?php endforeach; ?>
                            </div>
                        </div>
                        <?php endif; ?>

                        <!-- 评论区域 -->
                        <div class="detail-comments">
                            <h3>评论 (<?php echo count($comments); ?>)</h3>
                            <?php if (is_logged_in()): ?>
                            <div class="comment-form">
                                <form method="post" action="comment.php" onsubmit="return validateCommentForm();">
                                    <input type="hidden" name="type_id" value="<?php echo $id; ?>">
                                    <div class="form-group">
                                        <textarea name="content" placeholder="发表评论..." required></textarea>
                                    </div>
                                    <button type="submit" class="btn btn-primary">发表评论</button>
                                </form>
                            </div>
                            <?php else: ?>
                            <p class="login-hint">请<a href="login.php">登录</a>后发表评论</p>
                            <?php endif; ?>

                            <div class="comment-list">
                                <?php foreach ($comments as $comment): ?>
                                <div class="comment-item">
                                    <div class="comment-avatar">
                                        <?php echo substr($comment['username'], 0, 1); ?>
                                    </div>
                                    <div class="comment-content">
                                        <div class="comment-header">
                                            <span class="comment-author"><?php echo htmlspecialchars($comment['username']); ?></span>
                                            <span class="comment-time"><?php echo time_ago($comment['pubtime']); ?></span>
                                        </div>
                                        <div class="comment-text">
                                            <?php echo htmlspecialchars($comment['content']); ?>
                                        </div>
                                    </div>
                                </div>
                                <?php endforeach; ?>
                            </div>
                        </div>
                    </div>

                    <!-- 右侧边栏 -->
                    <div class="detail-sidebar">
                        <!-- 发布者信息 -->
                        <div class="sidebar-widget">
                            <h3>发布者</h3>
                            <div class="publisher-info">
                                <div class="publisher-avatar">
                                    <?php echo substr($publisher['userid'], 0, 1); ?>
                                </div>
                                <div class="publisher-details">
                                    <h4><?php echo htmlspecialchars($publisher['userid']); ?></h4>
                                    <p><?php echo htmlspecialchars($publisher['tname'] ?: $publisher['userid']); ?></p>
                                    <?php if ($publisher['per_certify'] == 1 || $publisher['com_certify'] == 1): ?>
                                    <div class="publisher-badges">
                                        <?php if ($publisher['per_certify'] == 1): ?><span class="badge badge-success">个人认证</span><?php endif; ?>
                                        <?php if ($publisher['com_certify'] == 1): ?><span class="badge badge-primary">企业认证</span><?php endif; ?>
                                    </div>
                                    <?php endif; ?>
                                </div>
                            </div>
                        </div>

                        <!-- 联系方式 -->
                        <div class="sidebar-widget">
                            <h3>联系方式</h3>
                            <div class="contact-info">
                                <div class="contact-item">
                                    <span class="contact-icon">👤</span>
                                    <span class="contact-value"><?php echo htmlspecialchars($info['contact_who']); ?></span>
                                </div>
                                <div class="contact-item">
                                    <span class="contact-icon">📞</span>
                                    <span class="contact-value"><?php echo htmlspecialchars($info['tel']); ?></span>
                                </div>
                                <?php if (!empty($info['qq'])): ?>
                                <div class="contact-item">
                                    <span class="contact-icon">💬</span>
                                    <span class="contact-value">QQ: <?php echo htmlspecialchars($info['qq']); ?></span>
                                </div>
                                <?php endif; ?>
                            </div>
                        </div>

                        <!-- 相关信息 -->
                        <div class="sidebar-widget">
                            <h3>相关信息</h3>
                            <ul class="related-list">
                                <?php foreach ($related_infos as $related): ?>
                                <li>
                                    <a href="info.php?id=<?php echo $related['id']; ?>">
                                        <?php echo htmlspecialchars($related['title']); ?>
                                    </a>
                                </li>
                                <?php endforeach; ?>
                            </ul>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </main>

    <!-- 图片模态框 -->
    <div id="imageModal" class="modal" onclick="closeImageModal()">
        <img id="modalImage" class="modal-content" onclick="event.stopPropagation()">
        <span class="close-modal" onclick="closeImageModal()">&times;</span>
    </div>

    <!-- 页脚 -->
    <footer class="footer">
        <div class="container">
            <div class="footer-section">
                <h3>关于我们</h3>
                <ul>
                    <li><a href="about.php?type=pingtaijianjie">平台简介</a></li>
                    <li><a href="about.php?type=service">服务说明</a></li>
                    <li><a href="about.php?type=contactus">联系方式</a></li>
                </ul>
            </div>
            <div class="footer-section">
                <h3>帮助中心</h3>
                <ul>
                    <li><a href="about.php?type=agreement">服务协议</a></li>
                    <li><a href="about.php?type=privacy">隐私政策</a></li>
                    <li><a href="about.php?type=dispute">纠纷处理</a></li>
                </ul>
            </div>
            <div class="footer-section">
                <h3>公司信息</h3>
                <ul>
                    <li><?php echo htmlspecialchars($config['company_name']); ?></li>
                    <li><?php echo htmlspecialchars($config['company_phone']); ?></li>
                    <li><?php echo htmlspecialchars($config['company_email']); ?></li>
                </ul>
            </div>
            <div class="footer-bottom">
                <p>© <?php echo date('Y'); ?> <?php echo htmlspecialchars($config['company_name']); ?> 版权所有</p>
                <p><a href="<?php echo $config['icp_url']; ?>" target="_blank"><?php echo htmlspecialchars($config['icp_number']); ?></a></p>
            </div>
        </div>
    </footer>

    <script src="assets/js/main.js"></script>
    <script>
    function showImageModal(src) {
        document.getElementById('modalImage').src = src;
        document.getElementById('imageModal').style.display = 'flex';
    }

    function closeImageModal() {
        document.getElementById('imageModal').style.display = 'none';
    }

    function validateCommentForm() {
        const content = document.querySelector('textarea[name="content"]').value.trim();
        if (content.length === 0) {
            alert('请输入评论内容');
            return false;
        }
        if (content.length > 500) {
            alert('评论内容不能超过500字');
            return false;
        }
        return true;
    }
    </script>
</body>
</html>"""

    def generate_functions_php(self):
        """生成通用函数库"""
        return """<?php
/**
 * 通用函数库
 */

// 数据库连接
function get_db() {
    global $config;
    static $db = null;
    
    if ($db === null) {
        $dsn = "mysql:host={$config['db_host']};dbname={$config['db_name']};charset={$config['db_charset']}";
        $options = [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
            PDO::ATTR_EMULATE_PREPARES => false,
        ];
        $db = new PDO($dsn, $config['db_user'], $config['db_pass'], $options);
    }
    
    return $db;
}

// 格式化数字
function format_number($num) {
    if ($num >= 100000000) {
        return number_format($num / 100000000, 1) . '亿';
    } else if ($num >= 10000) {
        return number_format($num / 10000, 1) . '万';
    } else {
        return number_format($num);
    }
}

// 时间友好显示
function time_ago($time) {
    $timestamp = is_numeric($time) ? $time : strtotime($time);
    $diff = time() - $timestamp;
    
    if ($diff < 60) {
        return '刚刚';
    } else if ($diff < 3600) {
        return floor($diff / 60) . '分钟前';
    } else if ($diff < 86400) {
        return floor($diff / 3600) . '小时前';
    } else if ($diff < 2592000) {
        return floor($diff / 86400) . '天前';
    } else {
        return date('Y-m-d', $timestamp);
    }
}

// 用户登录状态
function is_logged_in() {
    return isset($_SESSION['user_id']);
}

// 获取当前用户
function get_current_user() {
    return $_SESSION['username'] ?? '';
}

// 防XSS
function e($str) {
    return htmlspecialchars($str, ENT_QUOTES, 'UTF-8');
}

// 构建URL
function build_url($params) {
    $current = $_GET;
    $merged = array_merge($current, $params);
    unset($merged['page']);
    $query = http_build_query($merged);
    return '?' . $query;
}

// 获取最新信息
function get_latest_infos($limit = 20) {
    $db = get_db();
    $sql = "SELECT * FROM my_information WHERE status = 1 ORDER BY begintime DESC LIMIT ?";
    $stmt = $db->prepare($sql);
    $stmt->execute([$limit]);
    return $stmt->fetchAll();
}

// 获取分类信息
function get_categories() {
    $db = get_db();
    $sql = "SELECT * FROM my_category WHERE if_view = 1 ORDER BY catorder ASC";
    $stmt = $db->query($sql);
    return $stmt->fetchAll();
}

// 获取单个分类
function get_category($catid) {
    $db = get_db();
    $sql = "SELECT * FROM my_category WHERE catid = ?";
    $stmt = $db->prepare($sql);
    $stmt->execute([$catid]);
    return $stmt->fetch();
}

// 获取分类下的信息
function get_infos_by_category($catid, $page = 1, $page_size = 20) {
    $db = get_db();
    $offset = ($page - 1) * $page_size;
    
    if ($catid > 0) {
        $sql = "SELECT * FROM my_information WHERE catid = ? AND status = 1 ORDER BY begintime DESC LIMIT ? OFFSET ?";
        $stmt = $db->prepare($sql);
        $stmt->execute([$catid, $page_size, $offset]);
    } else {
        $sql = "SELECT * FROM my_information WHERE status = 1 ORDER BY begintime DESC LIMIT ? OFFSET ?";
        $stmt = $db->prepare($sql);
        $stmt->execute([$page_size, $offset]);
    }
    
    return $stmt->fetchAll();
}

// 获取信息详情
function get_info($id) {
    $db = get_db();
    $sql = "SELECT * FROM my_information WHERE id = ?";
    $stmt = $db->prepare($sql);
    $stmt->execute([$id]);
    return $stmt->fetch();
}

// 增加浏览量
function increase_hit($id) {
    $db = get_db();
    $sql = "UPDATE my_information SET hit = hit + 1 WHERE id = ?";
    $stmt = $db->prepare($sql);
    $stmt->execute([$id]);
}

// 获取用户信息
function get_member($id) {
    $db = get_db();
    $sql = "SELECT * FROM my_member WHERE id = ?";
    $stmt = $db->prepare($sql);
    $stmt->execute([$id]);
    return $stmt->fetch();
}

// 获取信息图片
function get_info_images($infoid) {
    $db = get_db();
    $sql = "SELECT * FROM my_info_img WHERE infoid = ? ORDER BY id ASC";
    $stmt = $db->prepare($sql);
    $stmt->execute([$infoid]);
    return $stmt->fetchAll();
}

// 获取评论
function get_comments($typeid) {
    $db = get_db();
    $sql = "SELECT c.*, m.userid as username FROM my_comment c
            LEFT JOIN my_member m ON c.userid = m.id
            WHERE c.typeid = ? AND c.type = 'information'
            ORDER BY c.pubtime DESC LIMIT 20";
    $stmt = $db->prepare($sql);
    $stmt->execute([$typeid]);
    return $stmt->fetchAll();
}

// 获取相关信息
function get_related_infos($catid, $exclude_id, $limit = 4) {
    $db = get_db();
    $sql = "SELECT * FROM my_information 
            WHERE catid = ? AND id != ? AND status = 1 
            ORDER BY begintime DESC LIMIT ?";
    $stmt = $db->prepare($sql);
    $stmt->execute([$catid, $exclude_id, $limit]);
    return $stmt->fetchAll();
}

// 获取地区列表
function get_areas() {
    $db = get_db();
    $sql = "SELECT * FROM my_area ORDER BY areaorder ASC";
    $stmt = $db->query($sql);
    return $stmt->fetchAll();
}

// 获取分类数量
function get_category_count($catid = 0) {
    $db = get_db();
    if ($catid > 0) {
        $sql = "SELECT COUNT(*) as count FROM my_information WHERE catid = ? AND status = 1";
        $stmt = $db->prepare($sql);
        $stmt->execute([$catid]);
    } else {
        $sql = "SELECT COUNT(*) as count FROM my_information WHERE status = 1";
        $stmt = $db->query($sql);
    }
    $result = $stmt->fetch();
    return $result['count'];
}

// 获取热门信息
function get_hot_infos($limit = 6) {
    $db = get_db();
    $sql = "SELECT * FROM my_information WHERE status = 1 ORDER BY hit DESC LIMIT ?";
    $stmt = $db->prepare($sql);
    $stmt->execute([$limit]);
    return $stmt->fetchAll();
}

// 获取信息总数
function get_info_count() {
    $db = get_db();
    $sql = "SELECT COUNT(*) as count FROM my_information WHERE status = 1";
    $stmt = $db->query($sql);
    $result = $stmt->fetch();
    return $result['count'];
}

// 获取用户总数
function get_user_count() {
    $db = get_db();
    $sql = "SELECT COUNT(*) as count FROM my_member WHERE status = 1";
    $stmt = $db->query($sql);
    $result = $stmt->fetch();
    return $result['count'];
}

// 获取公告
function get_announces($limit = 5) {
    $db = get_db();
    $sql = "SELECT * FROM my_announce 
            WHERE begintime <= NOW() AND (endtime IS NULL OR endtime >= NOW())
            ORDER BY pubdate DESC LIMIT ?";
    $stmt = $db->prepare($sql);
    $stmt->execute([$limit]);
    return $stmt->fetchAll();
}

// 获取分类图标
function get_category_icon($catid) {
    $icons = ['📱', '💼', '🏠', '🚗', '🎮', '📚', '💡', '🎨'];
    return $icons[$catid % count($icons)];
}

session_start();
?>"""

    def generate_report(self, files):
        """生成完成报告"""
        report = f"""# 信息发布平台搭建完成报告

**项目名称**：{self.config.get('site_name', '信息发布平台')}
**完成日期**：{datetime.now().strftime('%Y年%m月%d日')}
**项目类型**：PHP+MySQL信息发布平台

---

## 完成情况

### 已生成文件
{chr(10).join(f'- ✅ {file}' for file in files)}

### 数据库配置
- 数据库主机：{self.config.get('db_host', 'localhost')}
- 数据库名称：{self.config.get('db_name', 'bwicp')}
- 数据库用户：{self.config.get('db_user', 'root')}

### 网站配置
- 网站名称：{self.config.get('site_name', '')}
- 网站URL：{self.config.get('site_url', '')}
- SEO关键词：{self.config.get('site_keywords', '')}

### 公司信息
- 公司名称：{self.config.get('company_name', '')}
- 备案号：{self.config.get('icp_number', '')}
- 地址：{self.config.get('address', '')}
- 电话：{self.config.get('phone', '')}
- 邮箱：{self.config.get('email', '')}

### 收费配置
- 信息发布价格：¥{self.config.get('info_publish_price', 4.98)}/条
- 列表置顶价格：¥{self.config.get('info_upgrade_list_price', 30)}/天
- 首页置顶价格：¥{self.config.get('info_upgrade_index_price', 30)}/天
- 会员折扣率：{self.config.get('member_discount_rate', 0.8) * 100}%

---

## 下一步操作

1. **创建数据库**
   ```bash
   mysql -u root -p {self.config.get('db_name', 'bwicp')} < scticp.sql
   ```

2. **导入配置数据**
   ```bash
   mysql -u root -p {self.config.get('db_name', 'bwicp')} < update_config.sql
   ```

3. **配置Web服务器**
   - Apache/Nginx配置
   - 设置document_root指向项目目录
   - 配置PHP环境

4. **测试功能**
   - 访问首页测试
   - 用户注册登录测试
   - 信息发布测试

---

生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
生成器版本：1.0.0
"""
        return report

    def generate(self, output_dir):
        """生成完整项目"""
        self.project_path = Path(output_dir)
        self.project_path.mkdir(parents=True, exist_ok=True)

        files = []

        # 生成配置文件
        config_file = self.project_path / 'config.php'
        with open(config_file, 'w', encoding='utf-8') as f:
            f.write(self.generate_config_php())
        files.append('config.php')

        # 生成includes目录
        includes_dir = self.project_path / 'includes'
        includes_dir.mkdir(exist_ok=True)

        # 生成functions.php
        functions_file = includes_dir / 'functions.php'
        with open(functions_file, 'w', encoding='utf-8') as f:
            f.write(self.generate_functions_php())
        files.append('includes/functions.php')

        # 生成主要页面
        pages = [
            ('index.php', self.generate_index_php),
            ('list.php', self.generate_list_php),
            ('info.php', self.generate_info_php),
        ]

        for filename, generator in pages:
            file_path = self.project_path / filename
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write generator()
            files.append(filename)

        # 创建必要的目录
        dirs = ['assets/css', 'assets/js', 'uploads', 'sessions']
        for dir_name in dirs:
            (self.project_path / dir_name).mkdir(parents=True, exist_ok=True)

        # 生成占位符文件
        placeholder = """# 此文件需要从模板复制
# 请从以下位置复制文件到当前目录：
# assets/css/style.css, assets/js/main.js, logo.png, favicon.ico
# 数据库SQL文件：scticp.sql, update_config.sql
"""
        with open(self.project_path / 'README_FILES.txt', 'w', encoding='utf-8') as f:
            f.write(placeholder)

        # 生成报告
        report = self.generate_report(files)
        with open(self.project_path / '信息发布平台完成报告.md', 'w', encoding='utf-8') as f:
            f.write(report)

        print(f"✅ 项目已生成到: {output_dir}")
        print(f"✅ 共生成 {len(files)} 个PHP文件")
        print(f"✅ 共创建 {len(dirs)} 个目录")


def main():
    """命令行入口"""
    import sys

    if len(sys.argv) < 2:
        print("使用方法: python 信息发布平台生成器.py <config.json> [output_dir]")
        print("\n配置文件格式：")
        print(json.dumps({
            "db_host": "数据库主机",
            "db_name": "数据库名称",
            "db_user": "数据库用户",
            "db_pass": "数据库密码",
            "site_name": "网站名称",
            "site_url": "网站URL",
            "site_title": "网站标题",
            "site_keywords": "SEO关键词",
            "site_description": "网站描述",
            "company_name": "公司名称",
            "icp_number": "备案号",
            "address": "公司地址",
            "phone": "联系电话",
            "email": "电子邮箱",
            "info_publish_price": 4.98,
            "info_upgrade_list_price": 30,
            "info_upgrade_index_price": 30,
            "member_discount_rate": 0.8,
            "page_size": 20,
            "max_file_size": 5242880
        }, indent=2, ensure_ascii=False))
        return

    config_file = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else 'output'

    generator = InfoPlatformGenerator(config_file)
    generator.generate(output_dir)


if __name__ == '__main__':
    main()