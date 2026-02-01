#!/usr/bin/env pwsh
# -*- coding: utf-8 -*-
# 工作台启动脚本 - 带项目状态看板

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectDashboard = Join-Path $scriptPath "自动化套皮工具\project_dashboard.py"

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "   欢迎使用 iFlow 工作台" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# 显示项目状态看板
if (Test-Path $projectDashboard) {
    Write-Host "📊 正在加载项目状态...`n" -ForegroundColor Yellow
    python $projectDashboard
    Write-Host "`n========================================`n" -ForegroundColor Cyan
} else {
    Write-Host "⚠️  未找到项目看板脚本: $projectDashboard" -ForegroundColor Yellow
    Write-Host "`n========================================`n" -ForegroundColor Cyan
}

Write-Host "✅ 工作台已就绪！`n" -ForegroundColor Green