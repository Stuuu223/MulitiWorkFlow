#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能套皮助手
交互式套皮工具，支持从工作台或外部源复制项目
"""

import os
import sys
import json
import shutil
import subprocess
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

# 添加工具目录到路径
TOOL_DIR = Path(__file__).parent
RESKIN_TOOL = TOOL_DIR / "reskin_tool.py"


class ReskinAssistant:
    """智能套皮助手"""

    def __init__(self):
        self.workspace = Path("E:/MulitiWorkFlow/companyProjects")
        self.developing_dir = self.workspace / "开发中"
        self.resources_dir = self.workspace / "资源"
        self.temp_dir = self.workspace / "temp"

        # 确保目录存在
        self.temp_dir.mkdir(parents=True, exist_ok=True)

    def get_available_projects(self, source_type: str = "all") -> List[Dict[str, str]]:
        """
        获取可用的源项目列表

        Args:
            source_type: "workspace"（工作台）或 "resources"（资源）或 "all"（全部）

        Returns:
            项目列表，每个项目包含 name, path, type, size
        """
        projects = []

        if source_type in ["workspace", "all"]:
            # 获取工作台中的项目
            for project_dir in self.developing_dir.iterdir():
                if project_dir.is_dir():
                    projects.append({
                        "name": project_dir.name,
                        "path": str(project_dir),
                        "type": "workspace",
                        "size": self._get_dir_size(project_dir)
                    })

        if source_type in ["resources", "all"]:
            # 获取资源目录中的项目
            for project_dir in self.resources_dir.iterdir():
                if project_dir.is_dir():
                    projects.append({
                        "name": project_dir.name,
                        "path": str(project_dir),
                        "type": "resources",
                        "size": self._get_dir_size(project_dir)
                    })

        return projects

    def _get_dir_size(self, path: Path) -> str:
        """获取目录大小"""
        try:
            total_size = sum(f.stat().st_size for f in path.rglob('*') if f.is_file())
            if total_size < 1024:
                return f"{total_size} B"
            elif total_size < 1024 * 1024:
                return f"{total_size / 1024:.2f} KB"
            elif total_size < 1024 * 1024 * 1024:
                return f"{total_size / (1024 * 1024):.2f} MB"
            else:
                return f"{total_size / (1024 * 1024 * 1024):.2f} GB"
        except:
            return "未知"

    def create_project_folder(self, company_name: str) -> Path:
        """
        创建新项目文件夹

        Args:
            company_name: 公司名称

        Returns:
            新项目目录路径
        """
        project_dir = self.developing_dir / company_name
        project_dir.mkdir(parents=True, exist_ok=True)
        return project_dir

    def copy_from_workspace(self, source_path: str, target_path: str) -> bool:
        """
        从工作台复制项目

        Args:
            source_path: 源项目路径
            target_path: 目标路径

        Returns:
            是否成功
        """
        try:
            source = Path(source_path)
            target = Path(target_path)

            print(f"正在复制项目: {source.name}")
            print(f"源路径: {source}")
            print(f"目标路径: {target}")

            # 完整复制所有文件（包括大文件）
            if target.exists():
                shutil.rmtree(target)

            shutil.copytree(source, target)

            print(f"✅ 项目复制完成！")

            # 统计复制的文件
            file_count = sum(1 for _ in target.rglob('*') if _.is_file())
            print(f"📊 共复制 {file_count} 个文件")

            return True

        except Exception as e:
            print(f"❌ 复制失败: {e}")
            return False

    def copy_from_external(self, source_path: str, target_path: str) -> bool:
        """
        从外部复制项目（压缩包或文件夹）

        Args:
            source_path: 源路径（压缩包或文件夹）
            target_path: 目标路径

        Returns:
            是否成功
        """
        try:
            source = Path(source_path)
            target = Path(target_path)

            if not source.exists():
                print(f"❌ 源文件不存在: {source}")
                return False

            print(f"正在复制项目: {source.name}")
            print(f"源路径: {source}")
            print(f"目标路径: {target}")

            # 清空目标目录
            if target.exists():
                shutil.rmtree(target)
            target.mkdir(parents=True, exist_ok=True)

            # 判断是压缩包还是文件夹
            if source.is_file() and source.suffix in ['.zip', '.rar', '.7z', '.tar', '.gz']:
                # 解压缩
                print("📦 检测到压缩包，正在解压...")
                if source.suffix == '.zip':
                    import zipfile
                    with zipfile.ZipFile(source, 'r') as zip_ref:
                        zip_ref.extractall(target)
                elif source.suffix in ['.tar', '.gz']:
                    import tarfile
                    with tarfile.open(source, 'r:*') as tar_ref:
                        tar_ref.extractall(target)
                else:
                    print("⚠️ 不支持的压缩格式，请手动解压后重试")
                    return False
            else:
                # 直接复制文件夹
                shutil.copytree(source, target / source.name)

            print(f"✅ 项目复制完成！")

            # 统计复制的文件
            file_count = sum(1 for _ in target.rglob('*') if _.is_file())
            print(f"📊 共复制 {file_count} 个文件")

            return True

        except Exception as e:
            print(f"❌ 复制失败: {e}")
            return False

    def check_logo_favicon(self, project_path: Path) -> Dict[str, bool]:
        """
        检查 Logo 和 Favicon 是否存在

        Args:
            project_path: 项目路径

        Returns:
            {"logo": bool, "favicon": bool}
        """
        logo_exists = (project_path / "logo.png").exists()
        favicon_exists = (project_path / "favicon.ico").exists()

        return {
            "logo": logo_exists,
            "favicon": favicon_exists
        }

    def create_config_file(
        self,
        target_dir: str,
        company_info: Dict[str, str],
        logo_path: Optional[str] = None,
        favicon_path: Optional[str] = None,
        database_info: Optional[Dict[str, str]] = None
    ) -> str:
        """
        生成套皮配置文件

        Args:
            target_dir: 目标项目目录
            company_info: 公司信息
            logo_path: Logo文件路径
            favicon_path: Favicon文件路径
            database_info: 数据库信息

        Returns:
            配置文件路径
        """
        target_path = Path(target_dir)

        config = {
            "source_dir": str(target_path),
            "target_dir": str(target_path),
            "company": {
                "name": company_info.get("name", ""),
                "icp_number": company_info.get("icp_number", ""),
                "icp_url": company_info.get("icp_url", "https://beian.miit.gov.cn/"),
                "address": company_info.get("address", ""),
                "phone": company_info.get("phone", ""),
                "email": company_info.get("email", "")
            },
            "old_company_names": [],
            "domain": company_info.get("domain", ""),
        }

        # 添加 Logo 和 Favicon
        if logo_path:
            config["logo_path"] = logo_path
        if favicon_path:
            config["favicon_path"] = favicon_path

        # 添加数据库信息
        if database_info:
            config.update({
                "icp_db_name": database_info.get("icp_db_name", ""),
                "edi_db_name": database_info.get("edi_db_name", ""),
                "icp_db_user": database_info.get("icp_db_user", ""),
                "icp_db_pass": database_info.get("icp_db_pass", ""),
                "edi_db_user": database_info.get("edi_db_user", ""),
                "edi_db_pass": database_info.get("edi_db_pass", ""),
            })

        # 保存配置文件
        config_file = self.temp_dir / f"config_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)

        print(f"✅ 配置文件已生成: {config_file}")
        return str(config_file)

    def run_reskin_tool(self, config_file: str) -> bool:
        """
        运行套皮工具

        Args:
            config_file: 配置文件路径

        Returns:
            是否成功
        """
        try:
            print(f"\n🚀 开始执行套皮...")
            print(f"配置文件: {config_file}")

            # 运行套皮工具
            result = subprocess.run(
                [sys.executable, str(RESKIN_TOOL), config_file],
                cwd=str(TOOL_DIR),
                capture_output=True,
                text=True,
                encoding='utf-8'
            )

            print(result.stdout)
            if result.stderr:
                print("错误输出:", result.stderr)

            if result.returncode == 0:
                print("✅ 套皮完成！")
                return True
            else:
                print(f"❌ 套皮失败，返回码: {result.returncode}")
                return False

        except Exception as e:
            print(f"❌ 执行套皮工具失败: {e}")
            return False

    def generate_report(
        self,
        company_name: str,
        source_path: str,
        target_path: str,
        success: bool
    ) -> str:
        """
        生成套皮报告

        Args:
            company_name: 公司名称
            source_path: 源项目路径
            target_path: 目标项目路径
            success: 是否成功

        Returns:
            报告文件路径
        """
        report_file = Path(target_path) / "套皮完成报告.md"

        content = f"""# 套皮完成报告

**公司名称**: {company_name}
**套皮时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**套皮状态**: {'✅ 成功' if success else '❌ 失败'}

---

## 项目信息

- **源项目**: {source_path}
- **目标项目**: {target_path}

---

## 公司信息

| 项目 | 内容 |
|------|------|
| 公司名称 | {company_name} |
| 备案号 | - |
| 地址 | - |
| 电话 | - |
| 邮箱 | - |

---

## 文件统计

- **文件总数**: {sum(1 for _ in Path(target_path).rglob('*') if _.is_file())}
- **目录总数**: {sum(1 for _ in Path(target_path).rglob('*') if _.is_dir())}

---

## 后续操作

### 1. 检查文件
- [ ] 检查所有页面是否正常显示
- [ ] 检查公司信息是否正确
- [ ] 检查 Logo 和 Favicon

### 2. 数据库操作
- [ ] 导入 ICP 数据库
- [ ] 导入 EDI 数据库（如有）
- [ ] 更新时间戳

### 3. 部署
- [ ] 上传文件到服务器
- [ ] 配置域名
- [ ] 测试功能

---

**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"📋 套皮报告已生成: {report_file}")
        return str(report_file)


def main():
    """主函数 - 交互式套皮流程"""
    print("=" * 60)
    print("🚀 智能套皮助手")
    print("=" * 60)

    assistant = ReskinAssistant()

    # 步骤1：输入公司名称
    print("\n步骤1: 请输入新公司信息")
    print("-" * 60)
    company_name = input("公司名称: ").strip()
    if not company_name:
        print("❌ 公司名称不能为空")
        return

    # 步骤2：选择源项目类型
    print("\n步骤2: 选择源项目位置")
    print("-" * 60)
    print("1. 从工作台复制")
    print("2. 从其他地方复制")
    choice = input("请选择 (1/2): ").strip()

    source_path = ""

    if choice == "1":
        # 从工作台选择
        print("\n可用的源项目:")
        print("-" * 60)
        projects = assistant.get_available_projects("workspace")

        if not projects:
            print("❌ 工作台中没有可用的项目")
            return

        for i, project in enumerate(projects, 1):
            print(f"{i}. {project['name']} ({project['size']})")

        project_choice = input(f"\n请选择项目 (1-{len(projects)}): ").strip()
        try:
            project_index = int(project_choice) - 1
            if 0 <= project_index < len(projects):
                source_path = projects[project_index]['path']
            else:
                print("❌ 无效的选择")
                return
        except ValueError:
            print("❌ 无效的输入")
            return

    elif choice == "2":
        # 从其他地方复制
        print("\n请将源项目文件（压缩包或文件夹）放到以下位置:")
        print(f"{assistant.temp_dir}")
        input("\n放置完成后按 Enter 继续...")

        # 列出 temp 目录中的文件
        files = list(assistant.temp_dir.iterdir())
        if not files:
            print("❌ 没有找到文件")
            return

        print("\n找到的文件:")
        for i, file in enumerate(files, 1):
            size = file.stat().st_size
            size_str = f"{size / 1024 / 1024:.2f} MB" if size > 1024 * 1024 else f"{size / 1024:.2f} KB"
            print(f"{i}. {file.name} ({size_str})")

        file_choice = input(f"\n请选择文件 (1-{len(files)}): ").strip()
        try:
            file_index = int(file_choice) - 1
            if 0 <= file_index < len(files):
                source_path = str(files[file_index])
            else:
                print("❌ 无效的选择")
                return
        except ValueError:
            print("❌ 无效的输入")
            return
    else:
        print("❌ 无效的选择")
        return

    # 步骤3：创建新项目文件夹
    print("\n步骤3: 创建新项目文件夹")
    print("-" * 60)
    target_path = assistant.create_project_folder(company_name)
    print(f"✅ 项目文件夹已创建: {target_path}")

    # 步骤4：复制项目
    print("\n步骤4: 复制项目文件")
    print("-" * 60)

    if choice == "1":
        success = assistant.copy_from_workspace(source_path, str(target_path))
    else:
        success = assistant.copy_from_external(source_path, str(target_path))

    if not success:
        print("❌ 项目复制失败，套皮中止")
        return

    # 步骤5：检查 Logo 和 Favicon
    print("\n步骤5: 检查 Logo 和 Favicon")
    print("-" * 60)
    logo_favicon = assistant.check_logo_favicon(target_path)

    print(f"Logo: {'✅ 存在' if logo_favicon['logo'] else '❌ 不存在'}")
    print(f"Favicon: {'✅ 存在' if logo_favicon['favicon'] else '❌ 不存在'}")

    logo_action = input("\nLogo 和 Favicon 是否已手动更新？(y/n): ").strip().lower()
    if logo_action == 'y':
        print("✅ 将使用现有的 Logo 和 Favicon")
        logo_path = str(target_path / "logo.png")
        favicon_path = str(target_path / "favicon.ico")
    else:
        print("⚠️ 将保持原有的 Logo 和 Favicon")
        logo_path = None
        favicon_path = None

    # 步骤6：输入公司详细信息
    print("\n步骤6: 输入公司详细信息")
    print("-" * 60)
    company_info = {
        "name": company_name,
        "icp_number": input("备案号: ").strip(),
        "address": input("公司地址: ").strip(),
        "phone": input("联系电话: ").strip(),
        "email": input("电子邮箱: ").strip(),
        "domain": input("域名: ").strip()
    }

    # 步骤7：生成配置文件
    print("\n步骤7: 生成配置文件")
    print("-" * 60)
    config_file = assistant.create_config_file(
        str(target_path),
        company_info,
        logo_path,
        favicon_path
    )

    # 步骤8：执行套皮
    print("\n步骤8: 执行套皮")
    print("-" * 60)
    reskin_success = assistant.run_reskin_tool(config_file)

    # 步骤9：生成报告
    print("\n步骤9: 生成报告")
    print("-" * 60)
    assistant.generate_report(
        company_name,
        source_path,
        str(target_path),
        reskin_success
    )

    # 完成
    print("\n" + "=" * 60)
    if reskin_success:
        print("✅ 套皮流程完成！")
        print(f"项目路径: {target_path}")
    else:
        print("❌ 套皮流程失败，请检查错误信息")
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)