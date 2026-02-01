@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    Docker 工作台启动
echo ========================================
echo.

echo 📦 启动所有服务...
docker-compose up -d

echo.
echo 📊 服务状态:
docker-compose ps

echo.
echo ========================================
echo ✅ 服务已启动！
echo ========================================
echo.
echo 📝 常用命令:
echo   查看日志: docker-compose logs
echo   停止服务: docker-compose down
echo   重启服务: docker-compose restart
echo.
echo 🌐 访问站点:
echo   http://localhost/xycityparking.com
echo.

pause