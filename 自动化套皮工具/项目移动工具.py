#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目移动工具
用于将项目从"开发中"移动到"已完成"或其他目录
"""

import os
import shutil
import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional


class ProjectMover:
    """项目移动工具"""

    def __init__(self, workspace: str = None):
        """
        初始化项目移动工具

        Args:
            workspace: 工作台根目录，默认为 E:/MulitiWorkFlow/companyProjects
        """
        if workspace is None:
            self.workspace = Path("E:/MulitiWorkFlow/companyProjects")
        else:
            self.workspace = Path(workspace)

        self.developing_dir = self.workspace / "开发中"
        self.completed_dir = self.workspace / "已完成"
        self.resources_dir = self.workspace / "资源"

        # 确保目录存在
        self.developing_dir.mkdir(parents=True, exist_ok=True)
        self.completed_dir.mkdir(parents=True, exist_ok=True)
        self.resources_dir.mkdir(parents=True, exist_ok=True)

    def list_projects(self, status: str = "developing") -> List[Dict[str, str]]:
        """
        列出指定状态的项目

        Args:
            status: "developing"（开发中）或 "completed"（已完成）或 "all"（全部）

        Returns:
            项目列表，每个项目包含 name, path, type, size, file_count
        """
        projects = []

        source_dirs = []
        if status in ["developing", "all"]:
            source_dirs.append(self.developing_dir)
        if status in ["completed", "all"]:
            source_dirs.append(self.completed_dir)
        if status == "all":
            source_dirs.append(self.resources_dir)

        for source_dir in source_dirs:
            for project_dir in source_dir.iterdir():
                if project_dir.is_dir() and not project_dir.name.startswith('.'):
                    file_count = sum(1 for _ in project_dir.rglob('*') if _.is_file())
                    total_size = sum(f.stat().st_size for f in project_dir.rglob('*') if f.is_file())

                    # 确定项目类型
                    if source_dir == self.developing_dir:
                        project_type = "开发中"
                    elif source_dir == self.completed_dir:
                        project_type = "已完成"
                    else:
                        project_type = "资源"

                    projects.append({
                        "name": project_dir.name,
                        "path": str(project_dir),
                        "type": project_type,
                        "size": self._format_size(total_size),
                        "file_count": file_count
                    })

        return projects

    def _format_size(self, size_bytes: int) -> str:
        """格式化文件大小"""
        if size_bytes < 1024:
            return f"{size_bytes} B"
        elif size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.2f} KB"
        elif size_bytes < 1024 * 1024 * 1024:
            return f"{size_bytes / (1024 * 1024):.2f} MB"
        else:
            return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"

    def move_project(
        self,
        project_name: str,
        target_status: str = "completed",
        create_backup: bool = False
    ) -> bool:
        """
        移动项目到目标状态

        Args:
            project_name: 项目名称
            target_status: 目标状态 "completed"（已完成）或 "resources"（资源）
            create_backup: 是否创建备份

        Returns:
            是否成功
        """
        source_path = self.developing_dir / project_name

        if not source_path.exists():
            print(f"❌ 项目不存在: {project_name}")
            return False

        # 确定目标目录
        if target_status == "completed":
            target_dir = self.completed_dir
        elif target_status == "resources":
            target_dir = self.resources_dir
        else:
            print(f"❌ 无效的目标状态: {target_status}")
            return False

        target_path = target_dir / project_name

        # 检查目标路径是否已存在
        if target_path.exists():
            print(f"⚠️ 目标路径已存在: {target_path}")
            action = input("是否覆盖？(y/n): ").strip().lower()
            if action != 'y':
                print("❌ 操作已取消")
                return False

            # 删除已存在的目录
            shutil.rmtree(target_path)

        # 创建备份（如果需要）
        if create_backup:
            backup_dir = self.workspace / "backup" / f"{project_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            backup_dir.mkdir(parents=True, exist_ok=True)
            print(f"📦 创建备份: {backup_dir}")
            shutil.copytree(source_path, backup_dir)

        # 移动项目
        print(f"🚀 移动项目: {project_name}")
        print(f"   从: {source_path}")
        print(f"   到: {target_path}")

        try:
            shutil.move(str(source_path), str(target_path))
            print(f"✅ 项目移动成功！")
            return True
        except Exception as e:
            print(f"❌ 移动失败: {e}")
            return False

    def move_projects_by_pattern(
        self,
        pattern: str,
        target_status: str = "completed",
        create_backup: bool = False
    ) -> int:
        """
        按名称模式批量移动项目

        Args:
            pattern: 项目名称匹配模式（支持通配符 *）
            target_status: 目标状态
            create_backup: 是否创建备份

        Returns:
            成功移动的项目数量
        """
        from fnmatch import fnmatch

        # 获取开发中的所有项目
        projects = self.list_projects("developing")
        matching_projects = [p for p in projects if fnmatch(p["name"], pattern)]

        if not matching_projects:
            print(f"❌ 没有找到匹配的项目: {pattern}")
            return 0

        print(f"找到 {len(matching_projects)} 个匹配的项目:")
        for project in matching_projects:
            print(f"  - {project['name']} ({project['size']})")

        # 确认操作
        action = input("\n确认移动这些项目？(y/n): ").strip().lower()
        if action != 'y':
            print("❌ 操作已取消")
            return 0

        # 批量移动
        success_count = 0
        for project in matching_projects:
            if self.move_project(project["name"], target_status, create_backup):
                success_count += 1

        print(f"\n✅ 成功移动 {success_count}/{len(matching_projects)} 个项目")
        return success_count

    def generate_move_report(
        self,
        moved_projects: List[str],
        target_status: str
    ) -> str:
        """
        生成移动报告

        Args:
            moved_projects: 已移动的项目列表
            target_status: 目标状态

        Returns:
            报告文件路径
        """
        report_file = self.workspace / f"项目移动报告_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"

        content = f"""# 项目移动报告

**移动时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**目标状态**: {'已完成' if target_status == 'completed' else '资源'}
**移动数量**: {len(moved_projects)}

---

## 已移动项目

| 序号 | 项目名称 | 原路径 | 新路径 |
|------|---------|--------|--------|
"""

        for i, project_name in enumerate(moved_projects, 1):
            old_path = self.developing_dir / project_name
            if target_status == "completed":
                new_path = self.completed_dir / project_name
            else:
                new_path = self.resources_dir / project_name

            content += f"| {i} | {project_name} | {old_path} | {new_path} |\n"

        content += f"""

---

## 统计信息

- **开发中项目数**: {len([p for p in self.list_projects("developing")])}
- **已完成项目数**: {len([p for p in self.list_projects("completed")])}
- **资源项目数**: {len([p for p in self.list_projects("resources") if p["type"] == "资源"])}

---

**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"📋 移动报告已生成: {report_file}")
        return str(report_file)


def move_nanjing_projects():
    """快捷函数：移动南京星颂梦的项目"""
    print("=" * 60)
    print("🚀 移动南京星颂梦项目")
    print("=" * 60)

    mover = ProjectMover()

    # 查找南京星颂梦的项目
    projects = mover.list_projects("developing")
    nanjing_projects = [p for p in projects if "南京星颂梦" in p["name"]]

    if not nanjing_projects:
        print("❌ 没有找到南京星颂梦的项目")
        return

    print("\n找到以下项目:")
    for i, project in enumerate(nanjing_projects, 1):
        print(f"{i}. {project['name']} ({project['size']}, {project['file_count']} 个文件)")

    # 确认移动
    action = input("\n确认移动这些项目到「已完成」？(y/n): ").strip().lower()
    if action != 'y':
        print("❌ 操作已取消")
        return

    # 移动项目
    moved_projects = []
    for project in nanjing_projects:
        if mover.move_project(project["name"], "completed"):
            moved_projects.append(project["name"])

    # 生成报告
    if moved_projects:
        mover.generate_move_report(moved_projects, "completed")

        print("\n" + "=" * 60)
        print(f"✅ 成功移动 {len(moved_projects)} 个项目")
        print("=" * 60)


def main():
    """主函数 - 交互式项目移动"""
    import sys

    print("=" * 60)
    print("🚀 项目移动工具")
    print("=" * 60)

    mover = ProjectMover()

    # 检查命令行参数
    if len(sys.argv) > 1:
        command = sys.argv[1]

        if command == "--list":
            # 列出所有项目
            status = sys.argv[2] if len(sys.argv) > 2 else "developing"
            projects = mover.list_projects(status)

            print(f"\n{status.upper()} 项目列表:")
            print("-" * 60)
            for project in projects:
                print(f"  {project['name']} ({project['size']}, {project['file_count']} 个文件)")

        elif command == "--move":
            # 移动单个项目
            project_name = sys.argv[2] if len(sys.argv) > 2 else None
            if not project_name:
                print("❌ 请指定项目名称")
                return

            target_status = sys.argv[3] if len(sys.argv) > 3 else "completed"
            mover.move_project(project_name, target_status)

        elif command == "--move-pattern":
            # 按模式移动项目
            pattern = sys.argv[2] if len(sys.argv) > 2 else None
            if not pattern:
                print("❌ 请指定匹配模式")
                return

            target_status = sys.argv[3] if len(sys.argv) > 3 else "completed"
            mover.move_projects_by_pattern(pattern, target_status)

        elif command == "--nanjing":
            # 快捷移动南京项目
            move_nanjing_projects()

        else:
            print("❌ 未知命令")
            print_usage()

        return

    # 交互式菜单
    while True:
        print("\n请选择操作:")
        print("1. 列出开发中的项目")
        print("2. 列出已完成的项目")
        print("3. 列出所有项目")
        print("4. 移动单个项目")
        print("5. 按名称模式移动项目")
        print("6. 快捷移动南京星颂梦项目")
        print("0. 退出")

        choice = input("\n请选择 (0-6): ").strip()

        if choice == "0":
            print("👋 再见！")
            break

        elif choice == "1":
            projects = mover.list_projects("developing")
            print("\n开发中的项目:")
            for project in projects:
                print(f"  {project['name']} ({project['size']}, {project['file_count']} 个文件)")

        elif choice == "2":
            projects = mover.list_projects("completed")
            print("\n已完成的项目:")
            for project in projects:
                print(f"  {project['name']} ({project['size']}, {project['file_count']} 个文件)")

        elif choice == "3":
            projects = mover.list_projects("all")
            print("\n所有项目:")
            for project in projects:
                print(f"  [{project['type']}] {project['name']} ({project['size']}, {project['file_count']} 个文件)")

        elif choice == "4":
            projects = mover.list_projects("developing")
            if not projects:
                print("❌ 没有开发中的项目")
                continue

            print("\n开发中的项目:")
            for i, project in enumerate(projects, 1):
                print(f"{i}. {project['name']}")

            project_choice = input(f"\n请选择项目 (1-{len(projects)}): ").strip()
            try:
                project_index = int(project_choice) - 1
                if 0 <= project_index < len(projects):
                    project_name = projects[project_index]["name"]

                    print("\n目标状态:")
                    print("1. 已完成")
                    print("2. 资源")
                    status_choice = input("请选择 (1/2): ").strip()

                    target_status = "completed" if status_choice == "1" else "resources"
                    mover.move_project(project_name, target_status)
                else:
                    print("❌ 无效的选择")
            except ValueError:
                print("❌ 无效的输入")

        elif choice == "5":
            pattern = input("请输入项目名称模式 (支持 * 通配符): ").strip()
            print("\n目标状态:")
            print("1. 已完成")
            print("2. 资源")
            status_choice = input("请选择 (1/2): ").strip()
            target_status = "completed" if status_choice == "1" else "resources"
            mover.move_projects_by_pattern(pattern, target_status)

        elif choice == "6":
            move_nanjing_projects()

        else:
            print("❌ 无效的选择")


def print_usage():
    """打印使用说明"""
    print("""
项目移动工具使用说明:

命令行参数:
  --list [status]              列出项目 (developing/completed/all)
  --move <name> [status]       移动单个项目
  --move-pattern <pattern> [status]  按模式移动项目
  --nanjing                    快捷移动南京星颂梦项目

示例:
  python 项目移动工具.py --list developing
  python 项目移动工具.py --move "项目名" completed
  python 项目移动工具.py --move-pattern "南京*" completed
  python 项目移动工具.py --nanjing

交互式模式:
  python 项目移动工具.py
""")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断")
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()