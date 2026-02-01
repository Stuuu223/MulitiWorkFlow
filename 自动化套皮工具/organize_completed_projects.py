#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
整理已完成项目 - 创建待部署和已部署分类
"""

import shutil
from pathlib import Path
from datetime import datetime


def organize_completed_projects():
    """整理已完成项目"""

    base_path = Path(r"E:\MulitiWorkFlow\companyProjects")
    developing_path = base_path / "开发中"
    completed_path = base_path / "已完成"

    pending_deploy_path = completed_path / "待部署"
    deployed_path = completed_path / "已部署"

    print("=" * 60)
    print("📁 整理已完成项目")
    print("=" * 60)
    print(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    # 创建待部署和已部署文件夹
    print("📁 创建分类文件夹...")
    pending_deploy_path.mkdir(exist_ok=True)
    deployed_path.mkdir(exist_ok=True)
    print(f"  ✅ 创建: 待部署/")
    print(f"  ✅ 创建: 已部署/\n")

    # 移动现有的已完成项目到已部署
    print("📦 移动现有已完成项目到 [已部署]...")
    existing_projects = list(completed_path.iterdir())
    for project in existing_projects:
        if project.is_dir() and project.name in ["待部署", "已部署"]:
            continue

        dest = deployed_path / project.name
        if dest.exists():
            print(f"  ⚠️  跳过: {project.name} (目标已存在)")
            continue

        shutil.move(str(project), str(dest))
        print(f"  ✓ 移动: {project.name} → 已部署/")

    print(f"\n✅ 共移动 {len([p for p in existing_projects if p.is_dir() and p.name not in ['待部署', '已部署']])} 个项目\n")

    # 移动贵州元章到待部署
    yuanzhang_project = developing_path / "贵州元章科技有限公司"
    if yuanzhang_project.exists():
        print("📦 移动贵州元章到 [待部署]...")
        dest = pending_deploy_path / "贵州元章科技有限公司"
        if dest.exists():
            print(f"  ⚠️  跳过: 贵州元章科技有限公司 (目标已存在)")
        else:
            shutil.move(str(yuanzhang_project), str(dest))
            print(f"  ✓ 移动: 贵州元章科技有限公司 → 待部署/")
    else:
        print("⚠️  贵州元章科技有限公司 不存在，跳过移动")

    print("\n" + "=" * 60)
    print("✅ 项目整理完成！")
    print("=" * 60)

    # 显示最终结构
    print("\n📊 最终结构:")
    print("  companyProjects/")
    print("  ├── 开发中/")
    print("  └── 已完成/")
    print("      ├── 待部署/")
    print("      │   └── 贵州元章科技有限公司/")
    print("      └── 已部署/")
    print("          ├── 南京星颂梦网络科技有限公司表演网文ICPEDI/")
    print("          ├── 南京星颂梦网络科技有限公司ICPEDI/")
    print("          └── szxiaowu.cn/")


if __name__ == '__main__':
    print("⚠️  即将执行以下操作:\n")
    print("  1. 创建 companyProjects/已完成/待部署/")
    print("  2. 创建 companyProjects/已完成/已部署/")
    print("  3. 将现有3个已完成项目移到 [已部署]")
    print("  4. 将贵州元章移到 [待部署]")
    print("\n" + "=" * 60)

    confirm = input("确认执行？(输入 y 继续): ").strip().lower()
    if confirm == 'y':
        organize_completed_projects()
    else:
        print("❌ 操作已取消")