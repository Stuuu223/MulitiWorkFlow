#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目状态看板
快速查看所有项目的开发状态
"""

from pathlib import Path
from datetime import datetime, timedelta
import re


class ProjectDashboard:
    """项目状态看板"""
    
    def __init__(self, base_path: str = r"E:\MulitiWorkFlow\companyProjects"):
        self.base_path = Path(base_path)
        
    def scan_projects(self):
        """扫描所有项目"""
        projects = {
            "开发中": [],
            "待部署": [],
            "已部署": [],
            "其他": []
        }
        
        # 扫描开发中
        developing_path = self.base_path / "开发中"
        if developing_path.exists():
            for project in developing_path.iterdir():
                if project.is_dir() and not project.name.startswith("."):
                    projects["开发中"].append(self._get_project_info(project, "开发中"))
        
        # 扫描已完成/待部署
        pending_path = self.base_path / "已完成" / "待部署"
        if pending_path.exists():
            for project in pending_path.iterdir():
                if project.is_dir() and not project.name.startswith("."):
                    projects["待部署"].append(self._get_project_info(project, "待部署"))
        
        # 扫描已完成/已部署
        deployed_path = self.base_path / "已完成" / "已部署"
        if deployed_path.exists():
            for project in deployed_path.iterdir():
                if project.is_dir() and not project.name.startswith("."):
                    projects["已部署"].append(self._get_project_info(project, "已部署"))
        
        return projects
    
    def _get_project_info(self, project_path: Path, status: str) -> dict:
        """获取项目信息"""
        info = {
            "name": project_path.name,
            "status": status,
            "path": str(project_path),
            "last_modified": None,
            "domain": None,
            "company": None,
            "type": "未知"
        }
        
        # 获取最后修改时间
        if project_path.exists():
            stat = project_path.stat()
            info["last_modified"] = datetime.fromtimestamp(stat.st_mtime)
        
        # 尝试识别项目类型和域名
        self._detect_project_type(project_path, info)
        
        # 尝试读取配置文件获取公司信息
        self._read_config(project_path, info)
        
        return info
    
    def _detect_project_type(self, project_path: Path, info: dict):
        """识别项目类型和域名"""
        # 检查是否有域名子目录（标准结构）
        domain_dirs = []
        for item in project_path.iterdir():
            if item.is_dir() and "." in item.name and not item.name.startswith("."):
                domain_dirs.append(item.name)
        
        if domain_dirs:
            info["domain"] = domain_dirs[0]
            info["type"] = "ICP/EDI网站"
            
            # 检查是否有网文目录
            for item in project_path.iterdir():
                if item.is_dir() and "网文" in item.name:
                    info["type"] = "网文平台"
                    break
        elif "网文" in info["name"]:
            info["type"] = "网文平台"
        elif "ICP" in info["name"] or "EDI" in info["name"]:
            info["type"] = "ICP/EDI网站"
        elif "." in info["name"]:
            info["domain"] = info["name"]
            info["type"] = "网站"
    
    def _read_config(self, project_path: Path, info: dict):
        """读取配置文件"""
        # 查找 config.php
        config_paths = []
        for item in project_path.rglob("config.php"):
            if "data" in str(item):
                config_paths.append(item)
        
        if config_paths:
            config_file = config_paths[0]
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                    # 提取公司名
                    company_match = re.search(r"'SiteName'\s*=>\s*'([^']+)'", content)
                    if company_match:
                        info["company"] = company_match.group(1)
                    
                    # 提取域名
                    url_match = re.search(r"'SiteUrl'\s*=>\s*'([^']+)'", content)
                    if url_match and not info["domain"]:
                        url = url_match.group(1)
                        info["domain"] = url.replace("http://", "").replace("https://", "")
                    
                    # 提取备案号
                    beian_match = re.search(r"'SiteBeian'\s*=>\s*'([^']+)'", content)
                    if beian_match:
                        info["beian"] = beian_match.group(1)
            except Exception as e:
                pass
    
    def generate_alerts(self, projects: dict) -> list:
        """生成提醒"""
        alerts = []
        
        # 检查待部署项目的停留时间
        for project in projects["待部署"]:
            if project["last_modified"]:
                days_pending = (datetime.now() - project["last_modified"]).days
                if days_pending > 7:
                    alerts.append({
                        "level": "warning",
                        "message": f"⚠️  {project['name']} 已待部署 {days_pending} 天"
                    })
                elif days_pending > 3:
                    alerts.append({
                        "level": "info",
                        "message": f"ℹ️  {project['name']} 已待部署 {days_pending} 天"
                    })
        
        # 检查开发中的项目数量
        developing_count = len(projects["开发中"])
        if developing_count == 0:
            alerts.append({
                "level": "info",
                "message": "✅ 所有项目已完成开发"
            })
        elif developing_count > 5:
            alerts.append({
                "level": "warning",
                "message": f"⚠️  有 {developing_count} 个项目在开发中，注意项目进度"
            })
        
        # 检查是否有待部署项目
        pending_count = len(projects["待部署"])
        if pending_count > 0:
            alerts.append({
                "level": "info",
                "message": f"📦 有 {pending_count} 个项目待部署"
            })
        
        return alerts
    
    def display_dashboard(self):
        """显示项目看板"""
        print("\n" + "=" * 70)
        print("📊 项目状态看板")
        print("=" * 70)
        print(f"更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)
        
        # 扫描项目
        projects = self.scan_projects()
        
        # 显示统计
        self._display_summary(projects)
        
        # 显示提醒
        self._display_alerts(projects)
        
        # 显示项目列表
        self._display_projects(projects)
        
        print("=" * 70)
    
    def _display_summary(self, projects: dict):
        """显示统计信息"""
        print("\n📈 项目统计:")
        print(f"  🔨 开发中: {len(projects['开发中'])} 个")
        print(f"  📦 待部署: {len(projects['待部署'])} 个")
        print(f"  ✅ 已部署: {len(projects['已部署'])} 个")
    
    def _display_alerts(self, projects: dict):
        """显示提醒"""
        alerts = self.generate_alerts(projects)
        if alerts:
            print("\n🔔 提醒:")
            for alert in alerts:
                print(f"  {alert['message']}")
    
    def _display_projects(self, projects: dict):
        """显示项目列表"""
        # 显示开发中项目
        if projects["开发中"]:
            print("\n🔨 开发中项目:")
            for i, p in enumerate(projects["开发中"], 1):
                self._display_project_item(i, p)
        
        # 显示待部署项目
        if projects["待部署"]:
            print("\n📦 待部署项目:")
            for i, p in enumerate(projects["待部署"], 1):
                self._display_project_item(i, p)
        
        # 显示已部署项目
        if projects["已部署"]:
            print("\n✅ 已部署项目:")
            for i, p in enumerate(projects["已部署"], 1):
                self._display_project_item(i, p)
    
    def _display_project_item(self, index: int, project: dict):
        """显示单个项目"""
        company = project.get("company", project["name"])
        domain = project.get("domain", "-")
        ptype = project.get("type", "-")
        
        last_mod_str = "-"
        if project["last_modified"]:
            last_mod = project["last_modified"]
            now = datetime.now()
            if (now - last_mod).days == 0:
                last_mod_str = f"今天 {last_mod.strftime('%H:%M')}"
            elif (now - last_mod).days == 1:
                last_mod_str = f"昨天 {last_mod.strftime('%H:%M')}"
            elif (now - last_mod).days < 7:
                last_mod_str = f"{(now - last_mod).days}天前"
            else:
                last_mod_str = last_mod.strftime('%Y-%m-%d')
        
        print(f"  [{index}] {company}")
        print(f"      类型: {ptype} | 域名: {domain} | 更新: {last_mod_str}")


def main():
    """命令行入口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='项目状态看板')
    parser.add_argument('--path', type=str, default=r"E:\MulitiWorkFlow\companyProjects",
                        help='项目根路径')
    parser.add_argument('--alerts-only', action='store_true', help='只显示提醒')
    parser.add_argument('--summary-only', action='store_true', help='只显示统计')
    
    args = parser.parse_args()
    
    dashboard = ProjectDashboard(args.path)
    
    if args.alerts_only:
        projects = dashboard.scan_projects()
        alerts = dashboard.generate_alerts(projects)
        if alerts:
            for alert in alerts:
                print(alert['message'])
        else:
            print("✅ 无提醒")
    elif args.summary_only:
        projects = dashboard.scan_projects()
        dashboard._display_summary(projects)
    else:
        dashboard.display_dashboard()


if __name__ == '__main__':
    main()