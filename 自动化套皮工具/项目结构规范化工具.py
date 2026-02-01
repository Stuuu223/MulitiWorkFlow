#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目文件夹结构规范化工具
提供标准化的项目文件夹结构创建和重构功能
"""

import shutil
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime


class ProjectStructureStandardizer:
    """项目文件夹结构规范化工具"""
    
    # 标准项目结构规范
    STANDARD_STRUCTURE = {
        "description": "标准ICP/EDI网站项目结构",
        "version": "1.0",
        "structure": {
            "公司名称（中文）": {
                "域名（网站地址）": {
                    "data": "数据库文件（njssicp.sql, njssedi.sql）",
                    "shop": "商城系统（ECShop）",
                    "admin": "后台管理系统",
                    "include": "PHP包含文件",
                    "images": "图片资源",
                    "static": "静态资源",
                    "template": "模板文件",
                    "vendor": "第三方库",
                    "attachment": "附件目录",
                    "plugin": "插件目录",
                    "member": "会员系统",
                    "sms": "短信服务",
                    "m": "移动端",
                    "manage": "管理后台",
                    "admin-m": "管理后台备用",
                    "admin2": "管理后台备用2",
                    "assets-cy3": "资源文件",
                    "static-admin": "静态资源-管理",
                    "static-cfc": "静态资源-财付通",
                    "static-fbm": "静态资源-飞步",
                    "static-rd": "静态资源-热键",
                    "static-um1": "静态资源-优米1",
                    "static-xfs": "静态资源-星富商",
                    "static-yfw": "静态资源-一分钱",
                    "static-ykyy": "静态资源-优米运营",
                    "static_yg": "静态资源-优购",
                    "static_yk": "静态资源-优酷",
                    "360safe": "360安全",
                    "error": "错误页面",
                    "houtai": "后台管理",
                    "backup": "备份目录",
                    "BriStatic": "静态资源-布里",
                }
            }
        },
        "files": {
            "root": ["index.php", "index.html", "deploy.sh", ".htaccess", "nginx.htaccess"],
            "data": ["config.php", "config.db.php", "config.inc.php", "update_timestamps.php"],
            "shop": ["index.php", "includes/", "plugins/", "templates/", "data/", "themes/", "images/"],
        }
    }
    
    # ICP项目必需的目录和文件
    ICP_REQUIRED = {
        "directories": [
            "data", "shop", "admin", "include", "images", "static", "template", "vendor",
            "attachment", "plugin", "member", "sms", "m", "manage", "admin-m", "admin2",
            "assets-cy3", "static-admin", "static-cfc", "static-fbm", "static-rd", "static-um1",
            "static-xfs", "static-yfw", "static-ykyy", "static_yg", "static_yk",
            "360safe", "error", "houtai", "backup", "BriStatic"
        ],
        "files": [
            "index.php", "deploy.sh", ".htaccess"
        ],
        "data_files": [
            "config.php", "config.db.php", "config.inc.php", "update_timestamps.php"
        ],
        "sql_files": ["njssicp.sql", "njssedi.sql"]
    }
    
    def __init__(self, project_path: str):
        """
        初始化项目结构标准化工具
        
        Args:
            project_path: 项目根路径（如：E:/MulitiWorkFlow/companyProjects/开发中/贵州元章科技有限公司）
        """
        self.project_path = Path(project_path)
        
    def standardize_structure(self, company_name: str, domain: str, backup: bool = True) -> bool:
        """
        标准化项目文件夹结构
        
        Args:
            company_name: 公司名称（中文）
            domain: 域名（如：aitoufang.net）
            backup: 是否创建备份
            
        Returns:
            bool: 操作是否成功
        """
        print(f"\n{'='*60}")
        print(f"🏗️  标准化项目文件夹结构")
        print(f"{'='*60}")
        print(f"公司名称: {company_name}")
        print(f"域名: {domain}")
        print(f"项目路径: {self.project_path}")
        print(f"{'='*60}\n")
        
        # 检查项目路径是否存在
        if not self.project_path.exists():
            print(f"❌ 项目路径不存在: {self.project_path}")
            return False
        
        # 创建备份
        if backup:
            backup_path = self._create_backup(company_name)
            if backup_path:
                print(f"✅ 已创建备份: {backup_path}")
        
        # 分析当前结构
        print("\n📊 分析当前结构...")
        current_structure = self._analyze_current_structure()
        
        # 判断是否需要重构
        if self._is_standard_structure(current_structure):
            print("✅ 当前结构已是标准结构，无需重构")
            return True
        
        # 重构为标准结构
        print("\n🔄 重构为标准结构...")
        success = self._restructure_to_standard(company_name, domain)
        
        if success:
            print(f"\n✅ 项目结构标准化完成！")
            print(f"\n标准结构:")
            print(f"  {company_name}/")
            print(f"  └── {domain}/")
            print(f"      ├── data/")
            print(f"      ├── shop/")
            print(f"      ├── admin/")
            print(f"      └── ...")
        
        return success
    
    def _create_backup(self, company_name: str) -> Optional[Path]:
        """创建项目备份"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"backup_{timestamp}"
        backup_path = self.project_path.parent / f"{company_name}_备份_{timestamp}"
        
        try:
            shutil.copytree(self.project_path, backup_path)
            return backup_path
        except Exception as e:
            print(f"⚠️  创建备份失败: {e}")
            return None
    
    def _analyze_current_structure(self) -> Dict:
        """分析当前项目结构"""
        structure = {
            "has_domain_folder": False,
            "domain_folder_name": None,
            "top_level_dirs": [],
            "root_files": [],
            "data_exists": False,
            "data_location": None,
            "shop_exists": False,
            "shop_location": None
        }
        
        # 检查一级目录
        top_level_dirs = [d for d in self.project_path.iterdir() if d.is_dir()]
        structure["top_level_dirs"] = [d.name for d in top_level_dirs]
        
        # 检查是否有域名文件夹
        for d in top_level_dirs:
            if "." in d.name and not d.name.startswith("."):
                structure["has_domain_folder"] = True
                structure["domain_folder_name"] = d.name
                break
        
        # 检查根目录文件
        root_files = [f for f in self.project_path.iterdir() if f.is_file()]
        structure["root_files"] = [f.name for f in root_files]
        
        # 检查data目录位置
        if (self.project_path / "data").exists():
            structure["data_exists"] = True
            structure["data_location"] = "root"
        else:
            # 检查子目录中是否有data
            for d in top_level_dirs:
                if (d / "data").exists():
                    structure["data_exists"] = True
                    structure["data_location"] = d.name
                    break
        
        # 检查shop目录位置
        if (self.project_path / "shop").exists():
            structure["shop_exists"] = True
            structure["shop_location"] = "root"
        else:
            for d in top_level_dirs:
                if (d / "shop").exists():
                    structure["shop_exists"] = True
                    structure["shop_location"] = d.name
                    break
        
        return structure
    
    def _is_standard_structure(self, structure: Dict) -> bool:
        """判断是否已是标准结构"""
        # 标准结构：公司名/域名/站点文件
        return (
            structure["has_domain_folder"] and
            structure["domain_folder_name"] is not None and
            "." in structure["domain_folder_name"]
        )
    
    def _restructure_to_standard(self, company_name: str, domain: str) -> bool:
        """重构为标准结构"""
        domain_folder = self.project_path / domain
        
        try:
            # 如果已经有域名文件夹，跳过
            if domain_folder.exists():
                print(f"⚠️  域名文件夹已存在: {domain_folder.name}")
                print(f"   跳过重构")
                return True
            
            print(f"📁 创建域名文件夹: {domain_folder.name}")
            domain_folder.mkdir()
            
            # 移动所有站点文件到域名文件夹
            print("📦 移动站点文件...")
            moved_count = 0
            
            for item in self.project_path.iterdir():
                if item.name == domain:
                    continue
                if item.name.startswith("."):
                    continue
                if item.name == ".backup":
                    continue
                if item.name.startswith("backup_"):
                    continue
                
                try:
                    destination = domain_folder / item.name
                    shutil.move(str(item), str(destination))
                    moved_count += 1
                    print(f"  ✓ 移动: {item.name}")
                except Exception as e:
                    print(f"  ✗ 移动失败: {item.name} - {e}")
            
            print(f"\n✅ 共移动 {moved_count} 项")
            
            # 检查是否移动了data和shop
            if (domain_folder / "data").exists():
                print("  ✓ data 目录已移动")
            if (domain_folder / "shop").exists():
                print("  ✓ shop 目录已移动")
            
            return True
            
        except Exception as e:
            print(f"❌ 重构失败: {e}")
            return False
    
    def create_new_project(self, company_name: str, domain: str, base_path: str) -> Path:
        """
        创建新的标准结构项目
        
        Args:
            company_name: 公司名称（中文）
            domain: 域名
            base_path: 基础路径（如：E:/MulitiWorkFlow/companyProjects/开发中）
            
        Returns:
            Path: 创建的项目路径
        """
        project_path = Path(base_path) / company_name
        domain_path = project_path / domain
        
        print(f"\n{'='*60}")
        print(f"🏗️  创建新项目")
        print(f"{'='*60}")
        print(f"公司名称: {company_name}")
        print(f"域名: {domain}")
        print(f"项目路径: {project_path}")
        print(f"{'='*60}\n")
        
        # 创建公司文件夹
        if project_path.exists():
            print(f"⚠️  公司文件夹已存在: {project_path}")
        else:
            project_path.mkdir()
            print(f"✅ 创建公司文件夹: {project_path.name}")
        
        # 创建域名文件夹
        if domain_path.exists():
            print(f"⚠️  域名文件夹已存在: {domain_path.name}")
        else:
            domain_path.mkdir()
            print(f"✅ 创建域名文件夹: {domain_path.name}")
        
        # 创建标准目录结构
        print("\n📁 创建标准目录结构...")
        created_dirs = 0
        
        for dir_name in self.ICP_REQUIRED["directories"]:
            dir_path = domain_path / dir_name
            dir_path.mkdir(parents=True, exist_ok=True)
            created_dirs += 1
        
        print(f"✅ 创建 {created_dirs} 个目录")
        
        # 创建必需文件（空文件）
        print("\n📄 创建必需文件...")
        for file_name in self.ICP_REQUIRED["files"]:
            file_path = domain_path / file_name
            if not file_path.exists():
                file_path.touch()
                print(f"  ✓ {file_name}")
        
        print(f"\n✅ 项目结构创建完成！")
        print(f"\n标准结构:")
        print(f"  {company_name}/")
        print(f"  └── {domain}/")
        print(f"      ├── data/")
        print(f"      ├── shop/")
        print(f"      ├── admin/")
        print(f"      ├── include/")
        print(f"      ├── images/")
        print(f"      ├── static/")
        print(f"      ├── template/")
        print(f"      ├── vendor/")
        print(f"      ├── attachment/")
        print(f"      ├── plugin/")
        print(f"      ├── member/")
        print(f"      ├── sms/")
        print(f"      ├── m/")
        print(f"      ├── manage/")
        print(f"      ├── admin-m/")
        print(f"      ├── admin2/")
        print(f"      ├── assets-cy3/")
        print(f"      ├── static-admin/")
        print(f"      ├── static-cfc/")
        print(f"      ├── static-fbm/")
        print(f"      ├── static-rd/")
        print(f"      ├── static-um1/")
        print(f"      ├── static-xfs/")
        print(f"      ├── static-yfw/")
        print(f"      ├── static-ykyy/")
        print(f"      ├── static_yg/")
        print(f"      ├── static_yk/")
        print(f"      ├── 360safe/")
        print(f"      ├── error/")
        print(f"      ├── houtai/")
        print(f"      ├── backup/")
        print(f"      └── BriStatic/")
        print(f"      ├── index.php")
        print(f"      ├── deploy.sh")
        print(f"      └── .htaccess")
        
        return project_path
    
    def validate_structure(self, company_name: str, domain: str) -> Dict:
        """
        验证项目结构是否符合规范
        
        Args:
            company_name: 公司名称
            domain: 域名
            
        Returns:
            Dict: 验证结果
        """
        project_path = self.project_path / company_name / domain
        
        result = {
            "is_valid": True,
            "errors": [],
            "warnings": [],
            "missing_dirs": [],
            "missing_files": [],
            "extra_dirs": [],
            "extra_files": []
        }
        
        # 检查必需目录
        for dir_name in self.ICP_REQUIRED["directories"]:
            dir_path = project_path / dir_name
            if not dir_path.exists():
                result["missing_dirs"].append(dir_name)
                result["is_valid"] = False
        
        # 检查必需文件
        for file_name in self.ICP_REQUIRED["files"]:
            file_path = project_path / file_name
            if not file_path.exists():
                result["missing_files"].append(file_name)
                result["is_valid"] = False
        
        return result
    
    def get_structure_report(self) -> str:
        """生成结构报告"""
        structure = self._analyze_current_structure()
        
        report = []
        report.append("=" * 60)
        report.append("📊 项目结构分析报告")
        report.append("=" * 60)
        report.append(f"项目路径: {self.project_path}")
        report.append(f"分析时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("")
        report.append("当前结构:")
        report.append(f"  一级目录数: {len(structure['top_level_dirs'])}")
        report.append(f"  根文件数: {len(structure['root_files'])}")
        report.append("")
        report.append("关键目录位置:")
        report.append(f"  data 目录: {structure['data_location'] if structure['data_exists'] else '❌ 未找到'}")
        report.append(f"  shop 目录: {structure['shop_location'] if structure['shop_exists'] else '❌ 未找到'}")
        report.append(f"  域名文件夹: {structure['domain_folder_name'] if structure['has_domain_folder'] else '❌ 未找到'}")
        report.append("")
        report.append("结构类型:")
        if self._is_standard_structure(structure):
            report.append("  ✅ 标准结构（公司名/域名/站点文件）")
        else:
            report.append("  ⚠️  非标准结构（需要重构）")
        
        return "\n".join(report)


def main():
    """命令行入口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='项目文件夹结构规范化工具')
    parser.add_argument('project_path', type=str, help='项目路径')
    parser.add_argument('--company', type=str, help='公司名称（中文）')
    parser.add_argument('--domain', type=str, help='域名')
    parser.add_argument('--standardize', action='store_true', help='标准化项目结构')
    parser.add_argument('--validate', action='store_true', help='验证项目结构')
    parser.add_argument('--report', action='store_true', help='生成结构报告')
    parser.add_argument('--create', action='store_true', help='创建新项目')
    parser.add_argument('--base-path', type=str, default='E:/MulitiWorkFlow/companyProjects/开发中', help='创建新项目的基础路径')
    
    args = parser.parse_args()
    
    # 创建标准化工具
    standardizer = ProjectStructureStandardizer(args.project_path)
    
    if args.report:
        # 生成结构报告
        report = standardizer.get_structure_report()
        print(report)
    
    elif args.validate:
        # 验证结构
        if not args.company or not args.domain:
            print("❌ 验证模式需要提供 --company 和 --domain 参数")
            return
        
        result = standardizer.validate_structure(args.company, args.domain)
        
        print("\n验证结果:")
        print("=" * 60)
        
        if result["is_valid"]:
            print("✅ 项目结构符合规范")
        else:
            print("❌ 项目结构不符合规范")
        
        if result["missing_dirs"]:
            print(f"\n缺失的目录 ({len(result['missing_dirs'])}):")
            for dir_name in result["missing_dirs"]:
                print(f"  ❌ {dir_name}")
        
        if result["missing_files"]:
            print(f"\n缺失的文件 ({len(result['missing_files'])}):")
            for file_name in result["missing_files"]:
                print(f"  ❌ {file_name}")
        
        if result["warnings"]:
            print(f"\n警告 ({len(result['warnings'])}):")
            for warning in result["warnings"]:
                print(f"  ⚠️  {warning}")
    
    elif args.standardize:
        # 标准化结构
        if not args.company or not args.domain:
            print("❌ 标准化模式需要提供 --company 和 --domain 参数")
            return
        
        success = standardizer.standardize_structure(args.company, args.domain)
        return 0 if success else 1
    
    elif args.create:
        # 创建新项目
        if not args.company or not args.domain:
            print("❌ 创建模式需要提供 --company 和 --domain 参数")
            return
        
        project_path = standardizer.create_new_project(args.company, args.domain, args.base_path)
        print(f"\n🎉 新项目已创建: {project_path}")
        return 0
    
    else:
        # 默认：生成报告
        report = standardizer.get_structure_report()
        print(report)
    
    return 0


if __name__ == '__main__':
    exit(main())
