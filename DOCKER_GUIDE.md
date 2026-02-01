# Docker 工作台配置说明

## 📦 已创建的文件

```
E:\MulitiWorkFlow\
├── docker-compose.yml          # Docker 编排配置
├── docker-start.bat            # 快速启动脚本
├── add_docker_site.py          # 快速添加站点脚本
├── add_site_template.conf      # 站点配置模板
├── php/
│   ├── Dockerfile              # PHP 镜像构建
│   └── php.ini                 # PHP 配置
└── nginx/
    ├── nginx.conf              # Nginx 主配置
    └── conf.d/
        └── xycityparking.com.conf  # ICP 站点配置
```

## 🚀 快速开始

### 1. 安装 Docker Desktop

下载地址: https://desktop.docker.com/win/main/amd64/Docker%20Desktop%20Installer.exe

### 2. 启动服务

双击运行 `docker-start.bat` 或在终端运行：

```powershell
docker-compose up -d
```

### 3. 访问站点

- ICP: http://localhost/xycityparking.com
- EDI: http://localhost/xyweitu.com

## 📝 常用命令

```powershell
# 启动所有服务
docker-compose up -d

# 停止所有服务
docker-compose down

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs

# 重启某个服务
docker-compose restart nginx

# 查看某个服务的日志
docker-compose logs php
```

## ➕ 添加新站点

### 方式 1: 使用脚本

```powershell
python add_docker_site.py "公司名称" "域名"
```

示例:
```powershell
python add_docker_site.py "兴义市伟图智慧科技有限公司" "xyweitu.com"
```

### 方式 2: 手动添加

1. 复制 `add_site_template.conf`
2. 修改以下内容:
   - YOUR_DOMAIN.com -> 实际域名
   - YOUR_COMPANY -> 公司名称
   - YOUR_DOMAIN -> 域名文件夹名
3. 保存到 `nginx/conf.d/` 目录
4. 重启 Nginx: `docker-compose restart nginx`

## 🔧 配置说明

### 端口映射

- 80: Nginx (网站访问)
- 3306: MySQL (数据库)
- 6379: Redis (缓存)
- 9000: PHP-FPM

### 数据库连接

```
主机: mysql
端口: 3306
用户: root
密码: root
```

### Redis 连接

```
主机: redis
端口: 6379
```

## 📁 项目目录映射

```
E:\MulitiWorkFlow\companyProjects -> /var/www/projects
```

站点文件放在 `companyProjects/开发中/公司名/域名/` 下即可访问。

## ⚠️ 注意事项

1. 确保 Docker Desktop 已启动
2. 修改配置后需要重启对应服务
3. 数据库数据会持久化存储在 Docker 卷中
4. PHP 版本为 7.4，可根据需要修改 `php/Dockerfile`