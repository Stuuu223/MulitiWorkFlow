@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    欢迎使用 iFlow 工作台
echo ========================================
echo.
echo 📖 工作台功能概览:
echo   ├─ 项目管理：开发中 / 待部署 / 已部署
echo   ├─ 自动化套皮：一键复制并替换项目
echo   ├─ 数据工具：采集 / 清理 / 验证
echo   ├─ 样式工具：爬取 / 生成 / 变体
echo   └─ 代码模板：网文平台 / 信息发布平台
echo.
echo 📁 项目结构规范：
echo   公司名称（中文）/
echo   └── 域名.com/
echo       ├── data/          # 数据库文件
echo       ├── shop/          # 商城系统
echo       ├── admin/         # 后台管理
echo       └── ...
echo.
echo 📊 正在加载项目状态...
echo.

python "%~dp0自动化套皮工具\project_dashboard.py"

echo.
echo ========================================
echo ✅ 工作台已就绪！
echo ========================================
echo.
echo ⚠️  重要提醒：
echo    ❌ 不要让 iFlow 扫描大量文件（会卡死）
echo    ✅ 文件操作使用 Python（shutil, Path等）
echo    ✅ 用 glob/search 工具查找代码
echo.

code "%~dp0"