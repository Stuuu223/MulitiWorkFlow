#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
套皮自动化工具
自动完成网站套皮的所有操作
"""

import os
import re
import json
import shutil
import logging
import traceback
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('reskin.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class ReskinTool:
    """套皮工具"""
    
    def __init__(self, config: Dict[str, Any]):
        """
        初始化套皮工具

        Args:
            config: 配置字典，包含以下字段：
                - source_dir: 源项目目录
                - target_dir: 目标项目目录
                - company: 公司信息
                - domain: 域名
                - icp_db_name: ICP数据库名称（如：njssicp）
                - edi_db_name: EDI数据库名称（如：njssedi）
                - icp_db_user: ICP数据库用户
                - icp_db_pass: ICP数据库密码
                - edi_db_user: EDI数据库用户
                - edi_db_pass: EDI数据库密码
                - logo_path: Logo文件路径
                - favicon_path: Favicon文件路径
                - start_date: 开始日期（可选，默认前3个工作日）
        """
        self.config = config
        self.project_path = Path(config['target_dir'])
        self.source_path = Path(config['source_dir'])
        self.errors = []
        self.operations = []
        self.backup_dir = self.project_path / '.backup' / datetime.now().strftime('%Y%m%d_%H%M%S')

        # 创建备份目录
        self.backup_dir.mkdir(parents=True, exist_ok=True)
        logger.info(f"备份目录: {self.backup_dir}")

        # 计算开始日期（前3个工作日）
        if 'start_date' in config:
            self.start_date = config['start_date']
        else:
            self.start_date = self._get_workdays_ago(3)

        # 计算时间戳（生成100个工作时间戳，足够覆盖所有记录）
        self.timestamps = self._get_workday_timestamps(self.start_date, 100)
    
    def _get_workdays_ago(self, days: int) -> str:
        """获取过去n个工作日的日期"""
        current = datetime.now()
        workdays_ago = 0
        while workdays_ago < days:
            current -= timedelta(days=1)
            # 周一到周五（5）跳过周末
            weekday = current.weekday()
            if weekday >= 6:  # 周六=6, 周日=7
                current -= timedelta(days=weekday - 5)  # 跳到上周五
            else:
                workdays_ago += 1
        return current.strftime('%Y-%m-%d')
    
    def _get_workday_timestamps(self, start_date: str, count: int) -> List[int]:
        """获取工作日时间戳（工作时间9:00-18:00）"""
        start_dt = datetime.strptime(start_date, '%Y-%m-%d')
        timestamps = []
        found = 0
        current = start_dt
        
        while found < count:
            # 跳过周末（周六=5，周日=6）
            if current.weekday() >= 5:
                current = datetime(current.year, current.month, current.day, 9, 0, 0) + timedelta(days=1)
                continue
            
            # 生成该工作日内的多个时间戳（9:00-18:00，每小时一个）
            for hour in range(9, 18):  # 9点到17点
                for minute in [0, 30]:  # 每小时的0分和30分
                    ts = int(datetime(current.year, current.month, current.day, hour, minute, 0).timestamp())
                    timestamps.append(ts)
                    found += 1
                    if found >= count:
                        break
                if found >= count:
                    break
            
            # 下一天
            current = datetime(current.year, current.month, current.day, 9, 0, 0) + timedelta(days=1)
        
        return timestamps

    def _backup_file(self, file_path: Path) -> bool:
        """
        备份文件到备份目录

        Args:
            file_path: 要备份的文件路径

        Returns:
            备份是否成功
        """
        if not file_path.exists():
            return False

        try:
            # 计算相对路径
            relative_path = file_path.relative_to(self.project_path)
            backup_path = self.backup_dir / relative_path

            # 创建备份目录
            backup_path.parent.mkdir(parents=True, exist_ok=True)

            # 复制文件
            shutil.copy2(file_path, backup_path)
            logger.info(f"✓ 备份文件: {file_path} -> {backup_path}")
            self.operations.append(f"备份: {file_path}")
            return True
        except Exception as e:
            logger.error(f"✗ 备份失败: {file_path} - {e}")
            self.errors.append(f"备份失败: {file_path} - {e}")
            return False

    def _fix_decimal_fields(self, content: str) -> str:
        """
        自动修复decimal字段定义

        Args:
            content: SQL内容

        Returns:
            修复后的SQL内容
        """
        fixed_count = 0

        # 查找所有decimal定义
        pattern = r'decimal\((\d+),\s*(\d+)\)'

        def replace_decimal(match):
            nonlocal fixed_count
            precision = int(match.group(1))
            scale = int(match.group(2))

            # 检查scale是否过大（超过10可能是时间戳错误）
            if scale > 10:
                fixed_count += 1
                logger.info(f"✓ 修复decimal字段: decimal({precision}, {scale}) -> decimal({precision}, 2)")
                return f'decimal({precision}, 2)'
            return match.group(0)

        content = re.sub(pattern, replace_decimal, content)

        if fixed_count > 0:
            logger.info(f"✓ 共修复 {fixed_count} 个decimal字段")
            self.operations.append(f"修复 {fixed_count} 个decimal字段")

        return content

    def _fix_user_id_type(self, content: str) -> str:
        """
        自动修复user_id字段类型

        Args:
            content: SQL内容

        Returns:
            修复后的SQL内容
        """
        fixed_count = 0

        # 查找user_id字段定义
        pattern = r'`user_id`\s+(\w+)\s*(\(\d+\))?\s*unsigned'

        def replace_user_id(match):
            nonlocal fixed_count
            field_type = match.group(1)

            # 检查是否是mediumint
            if 'mediumint' in field_type.lower():
                fixed_count += 1
                logger.info(f"✓ 修复user_id类型: {field_type} -> int(10) unsigned")
                return match.group(0).replace(field_type, 'int(10)', 1)
            return match.group(0)

        content = re.sub(pattern, replace_user_id, content)

        if fixed_count > 0:
            logger.info(f"✓ 共修复 {fixed_count} 个user_id字段")
            self.operations.append(f"修复 {fixed_count} 个user_id字段")

        return content

    def _check_data_size(self, content: str) -> List[str]:
        """
        检查数据大小是否超限

        Args:
            content: SQL内容

        Returns:
            警告信息列表
        """
        warnings = []

        # 查找INSERT语句中的user_id值
        pattern = r'INSERT INTO.*?VALUES.*?;\s*'
        insert_statements = re.findall(pattern, content, re.IGNORECASE | re.DOTALL)

        for stmt in insert_statements:
            # 检查user_id值是否超过mediumint最大值
            user_id_pattern = r'(\d{10,})'  # 10位以上的数字
            matches = re.finditer(user_id_pattern, stmt)

            for match in matches:
                value = int(match.group(1))
                if value > 16777215:  # mediumint最大值
                    line_num = content[:match.start()].count('\n') + 1
                    warning = f"第{line_num}行: 值{value}超过mediumint最大值16777215"
                    warnings.append(warning)
                    logger.warning(f"⚠ {warning}")

        if warnings:
            logger.warning(f"⚠ 发现 {len(warnings)} 个数据大小问题")
            self.operations.append(f"检查发现 {len(warnings)} 个数据大小问题")

        return warnings

    def execute(self) -> bool:
        """执行套皮操作"""
        logger.info("=" * 60)
        logger.info("开始套皮操作")
        logger.info("=" * 60)
        logger.info(f"源项目: {self.source_path}")
        logger.info(f"目标项目: {self.project_path}")
        logger.info(f"公司: {self.config['company']['name']}")
        logger.info(f"域名: {self.config['domain']}")

        print(f"🚀 开始套皮操作...")
        print(f"📁 源项目: {self.source_path}")
        print(f"📁 目标项目: {self.project_path}")
        print(f"🏢 公司: {self.config['company']['name']}")
        print(f"🌐 域名: {self.config['domain']}")

        try:
            # 1. 替换Logo和Favicon
            self._replace_logos()
            
            # 2. 更新主站配置文件
            self._update_site_config()
            
            # 3. 更新主站数据库配置文件
            self._update_site_db_config()
            
            # 4. 更新商城配置文件
            self._update_shop_config()
            
            # 5. 更新ICP数据库
            self._update_icp_database()
            
            # 6. 更新EDI数据库
            self._update_edi_database()
            
            # 7. 更新时间戳
            self._update_timestamps()
            
            # 8. 生成报告
            self._generate_report()

            logger.info("=" * 60)
            logger.info("套皮操作完成")
            logger.info(f"共执行 {len(self.operations)} 个操作")
            if self.errors:
                logger.warning(f"遇到 {len(self.errors)} 个错误")
            logger.info("=" * 60)

            print(f"✅ 套皮操作完成！")
            print(f"📊 共执行 {len(self.operations)} 个操作")
            if self.errors:
                print(f"⚠️ 遇到 {len(self.errors)} 个错误，请查看日志")
            print(f"📝 日志文件: {self.project_path / 'reskin.log'}")
            return True

        except Exception as e:
            logger.error(f"套皮操作失败: {e}")
            logger.error(traceback.format_exc())
            print(f"❌ 套皮操作失败: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def _replace_logos(self):
        """替换Logo和Favicon"""
        logo_path = self.config.get('logo_path')
        favicon_path = self.config.get('favicon_path')

        logger.info("开始替换Logo和Favicon")

        if logo_path and os.path.exists(logo_path):
            # 复制Logo到根目录
            shutil.copy2(logo_path, self.project_path / 'logo.png')
            logger.info(f"✓ Logo已替换（根目录）: {logo_path} -> {self.project_path / 'logo.png'}")
            print(f"✅ Logo已替换（根目录）: {logo_path} -> {self.project_path / 'logo.png'}")
            self.operations.append(f"替换Logo（根目录）: {logo_path} -> {self.project_path / 'logo.png'}")

            # 复制Logo到site目录
            site_logo_path = self.project_path / 'site' / 'logo.png'
            shutil.copy2(logo_path, site_logo_path)
            logger.info(f"✓ Logo已替换（site目录）: {logo_path} -> {site_logo_path}")
            print(f"✅ Logo已替换（site目录）: {logo_path} -> {site_logo_path}")
            self.operations.append(f"替换Logo（site目录）: {logo_path} -> {site_logo_path}")

            # 复制Logo到site/shop目录
            shop_logo_path = self.project_path / 'site' / 'shop' / 'logo.png'
            shutil.copy2(logo_path, shop_logo_path)
            logger.info(f"✓ Logo已替换（site/shop目录）: {logo_path} -> {shop_logo_path}")
            print(f"✅ Logo已替换（site/shop目录）: {logo_path} -> {shop_logo_path}")
            self.operations.append(f"替换Logo（site/shop目录）: {logo_path} -> {shop_logo_path}")
        else:
            print(f"⚠️ Logo文件不存在: {logo_path}")
            self.errors.append(f"Logo文件不存在: {logo_path}")
        
        if favicon_path and os.path.exists(favicon_path):
            # 复制Favicon到根目录
            shutil.copy2(favicon_path, self.project_path / 'favicon.ico')
            print(f"✅ Favicon已替换（根目录）: {favicon_path} -> {self.project_path / 'favicon.ico'}")
            self.operations.append(f"替换Favicon（根目录）: {favicon_path} -> {self.project_path / 'favicon.ico'}")
            
            # 复制Favicon到site目录
            site_favicon_path = self.project_path / 'site' / 'favicon.ico'
            shutil.copy2(favicon_path, site_favicon_path)
            print(f"✅ Favicon已替换（site目录）: {favicon_path} -> {site_favicon_path}")
            self.operations.append(f"替换Favicon（site目录）: {favicon_path} -> {site_favicon_path}")
            
            # 复制Favicon到site/shop目录
            shop_favicon_path = self.project_path / 'site' / 'shop' / 'favicon.ico'
            shutil.copy2(favicon_path, shop_favicon_path)
            print(f"✅ Favicon已替换（site/shop目录）: {favicon_path} -> {shop_favicon_path}")
            self.operations.append(f"替换Favicon（site/shop目录）: {favicon_path} -> {shop_favicon_path}")
        else:
            print(f"⚠️ Favicon文件不存在: {favicon_path}")
            self.errors.append(f"Favicon文件不存在: {favicon_path}")
    
    def _update_site_config(self):
        """更新主站配置文件"""
        config_file = self.project_path / 'data' / 'config.php'
        
        if not config_file.exists():
            print(f"⚠️ 主站配置文件不存在: {config_file}")
            self.errors.append(f"主站配置文件不存在: {config_file}")
            return
        
        # 读取原文件
        with open(config_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 公司信息映射
        company = self.config['company']
        company_mapping = {
            '南京时势斯讯网络科技有限公司': '南京星颂梦网络科技有限公司',
            '13750077158': '13242251671',
            '3579065006@qq.com': '13242251671@163.com',
            '江苏省南京市江宁区天元中路128号诚基大厦2幢808室（江宁开发区）': '广州市番禺区南村镇万博一路101号中北科创中心16层1605室',
            '13750077158': '13242251671',
            '3579065006@qq.com': '13242251671@163.com',
        }
        
        # 执行替换
        replacements = [
            ('南京时势斯讯网络科技有限公司', company['name']),
            ('苏ICP备2025216383号-1', company['icp_number']),
            ('13750077158', company['phone']),
            ('3579065006@qq.com', company['email']),
            ('http://sssixun.xyz', f"http://{self.config['domain']}"),
        ]
        
        for old_value, new_value in replacements:
            content = content.replace(old_value, new_value)
        
        # 使用正则表达式替换SiteAddress字段（更可靠）
        content = re.sub(r"'SiteAddress'\s*=>\s*'[^']*'", f"'SiteAddress' => '{company['address']}'", content)
        
        # 写回文件
        with open(config_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✅ 主站配置文件已更新: {config_file}")
        self.operations.append(f"更新主站配置: {config_file}")
    
    def _update_site_db_config(self):
        """更新主站数据库配置文件"""
        config_file = self.project_path / 'data' / 'config.db.php'
        
        if not config_file.exists():
            print(f"⚠️ 主站数据库配置文件不存在: {config_file}")
            self.errors.append(f"主站数据库配置文件不存在: {config_file}")
            return
        
        # 读取原文件
        with open(config_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 执行替换（使用正则表达式）
        content = re.sub(r'\$db_name\s*=\s*"[^"]+";', f'$db_name    = "{self.config["icp_db_name"]}";', content)
        content = re.sub(r'\$db_user\s*=\s*"[^"]+";', f'$db_user    = "{self.config["icp_db_user"]}";', content)
        content = re.sub(r'\$cookiedomain\s*=\s*"[^"]+";', f'$cookiedomain = "{self.config["domain"]}";', content)
        
        # 写回文件
        with open(config_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✅ 主站数据库配置文件已更新: {config_file}")
        self.operations.append(f"更新主站数据库配置: {config_file}")
    
    def _update_shop_config(self):
        """更新商城配置文件"""
        config_files = [
            self.project_path / 'data' / 'shop' / 'data' / 'config.php',
            self.project_path / 'site' / 'shop' / 'data' / 'database.php'
        ]
        
        for config_file in config_files:
            if not config_file.exists():
                print(f"⚠️ 商城配置文件不存在: {config_file}")
                self.errors.append(f"商城配置文件不存在: {config_file}")
                continue
            
            # 读取原文件
            with open(config_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 执行替换（使用正则表达式）
            content = re.sub(r'\$db_name\s*=\s*"[^"]+";', f'$db_name   = "{self.config["icp_db_name"]}";', content)
            content = re.sub(r'\$db_user\s*=\s*"[^"]+";', f'$db_user   = "{self.config["icp_db_user"]}";', content)
            content = re.sub(r'\$db_pass\s*=\s*"[^"]+";', f'$db_pass   = "{self.config["icp_db_pass"]}";', content)
            
            # 写回文件
            with open(config_file, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print(f"✅ 商城配置文件已更新: {config_file}")
            self.operations.append(f"更新商城配置: {config_file}")
    
    def _find_sql_file_intelligent(self, db_type: str):
        """智能识别SQL文件
        
        Args:
            db_type: 数据库类型 ('icp' 或 'edi')
            
        Returns:
            Path: 找到的SQL文件路径，如果未找到返回None
        """
        logger.info(f"智能识别 {db_type.upper()} SQL 文件...")
        
        # 定义优先级模式（从高到低）
        patterns = {
            'icp': [
                'njssicp.sql',           # 标准命名（最高优先级）
                'njssicp_*.sql',         # 带日期/时间戳
                '*icp*.sql',             # 包含icp的文件
            ],
            'edi': [
                'njssedi.sql',           # 标准命名（最高优先级）
                'njssedi_*.sql',         # 带日期/时间戳
                '*edi*.sql',             # 包含edi的文件
            ]
        }
        
        if db_type not in patterns:
            logger.error(f"不支持的数据库类型: {db_type}")
            return None
        
        # 按优先级查找
        for pattern in patterns[db_type]:
            matches = list(self.project_path.glob(pattern))
            if matches:
                # 过滤备份文件
                matches = [m for m in matches if 'backup' not in m.name.lower() and 'bak' not in m.name.lower()]
                
                if matches:
                    # 按优先级排序：标准命名 > 带日期 > 其他
                    def sort_priority(f):
                        name = f.name.lower()
                        # 标准命名优先级最高
                        if name == f'njs{db_type}.sql':
                            return 1
                        # 带日期的次之
                        elif '_20' in name:
                            return 2
                        # 其他
                        else:
                            return 3
                    
                    matches.sort(key=sort_priority)
                    selected = matches[0]
                    
                    logger.info(f"找到 {db_type.upper()} SQL 文件: {selected.name}")
                    
                    # 如果有多个候选文件，打印警告
                    if len(matches) > 1:
                        logger.warning(f"发现 {len(matches)} 个候选文件，自动选择: {selected.name}")
                        logger.warning(f"其他候选文件: {', '.join([m.name for m in matches[1:]])}")
                    
                    return selected
        
        # 未找到文件
        logger.warning(f"未找到 {db_type.upper()} SQL 文件")
        return None
    
    def _update_icp_database(self):
        """更新ICP数据库文件"""
        # 使用智能识别查找SQL文件
        sql_file = self._find_sql_file_intelligent('icp')

        if not sql_file:
            logger.error(f"ICP SQL 文件查找失败")
            self.errors.append(f"ICP数据库文件查找失败")
            return

        # 读取原文件
        with open(sql_file, 'r', encoding='utf-8') as f:
            content = f.read()

        logger.info(f"开始处理ICP数据库: {sql_file}")

        # 自动修复decimal字段
        content = self._fix_decimal_fields(content)

        # 自动修复user_id类型
        content = self._fix_user_id_type(content)

        # 检查数据大小
        warnings = self._check_data_size(content)
        if warnings:
            logger.warning(f"ICP数据库有 {len(warnings)} 个数据大小问题")

        # 更新公司信息（所有可能的旧公司名称）
        company = self.config['company']

        # 旧公司名称列表（包括完整名称和简称）
        old_company_names = [
            '南京时势斯讯网络科技有限公司',
            '南京三三信息技术有限公司',
            '南京三三信息科技有限公司',
            '四川千路文化传媒有限公司',
            '千路传媒',
        ]

        # 替换所有旧公司名称
        for old_name in old_company_names:
            content = content.replace(old_name, company['name'])

        # 替换其他联系信息
        replacements = {
            '13750077158': company['phone'],
            '3579065006@qq.com': company['email'],
            '江苏省南京市江宁区天元中路128号诚基大厦2幢808室（江宁开发区）': company['address'],
            '苏ICP备2025216383号-1': company['icp_number'],
            '蜀ICP备2025124836号-3': company['icp_number'],
            '18000000000': company['phone'],
            'admin@example.com': company['email'],
            '南京市江宁区秣陵街道双龙大道1222号': company['address'],
        }

        for old, new in replacements.items():
            content = content.replace(old, new)

        # 注意：不再更新时间戳，避免将时间戳错误插入到其他字段
        # 时间戳应该保持原样，或者使用PHP脚本在部署后更新

        # 保存更新后的SQL文件
        output_file = self.project_path / 'data' / 'njssicp.sql'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(content)

        logger.info(f"✓ ICP数据库已更新: {output_file}")
        print(f"✅ ICP数据库已更新: {output_file}")
        self.operations.append(f"更新ICP数据库: {output_file}")
    
    def _update_edi_database(self):
        """更新EDI数据库文件"""
        # 使用智能识别查找SQL文件
        sql_file = self._find_sql_file_intelligent('edi')
        
        if not sql_file:
            logger.error(f"EDI SQL 文件查找失败")
            self.errors.append(f"EDI数据库文件查找失败")
            return
        
        # 读取原文件
        with open(sql_file, 'r', encoding='utf-8') as f:
            content = f.read()

        logger.info(f"开始处理EDI数据库: {sql_file}")

        # 自动修复decimal字段
        content = self._fix_decimal_fields(content)

        # 自动修复user_id类型
        content = self._fix_user_id_type(content)

        # 检查数据大小
        warnings = self._check_data_size(content)
        if warnings:
            logger.warning(f"EDI数据库有 {len(warnings)} 个数据大小问题")

        # 更新shop_config表的公司信息
        company = self.config['company']
        old_company = '南京时势斯讯网络科技有限公司'
        new_company = company['name']
        
        content = content.replace(f"'{old_company}'", f"'{new_company}'")
        
        # 更新dsc_goods表的add_time时间戳（替换所有记录的add_time）
        # 使用正则表达式匹配所有记录的时间戳
        # dsc_goods表结构：(goods_id, ..., add_time, ...)
        # add_time是第35个字段
        # 使用更简单的正则表达式，匹配记录中的第35个字段
        # 由于字段太多，使用正则表达式匹配每条记录的35个字段前缀
        pattern = r"\(\d+,'[^']*','[^']*',[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,[^,]+,(\d+)"
        match_count = 0
        
        def replace_add_time(match):
            nonlocal match_count
            if match_count < len(self.timestamps):
                old_ts = match.group(1)
                new_ts = str(self.timestamps[match_count])
                match_count += 1
                return match.group(0).replace(old_ts, new_ts, 1)  # 只替换第一个匹配
            return match.group(0)
        
        content = re.sub(pattern, replace_add_time, content)
        
        # 替换所有旧公司名称（包括完整名称和简称）
        old_company_names = [
            '南京时势斯讯网络科技有限公司',
            '南京三三信息技术有限公司',
            '南京三三信息科技有限公司',
            '四川千路文化传媒有限公司',
            '千路传媒',
        ]
        
        for old_name in old_company_names:
            content = content.replace(old_name, company['name'])
        
        # 替换其他联系信息
        replacements = {
            '19812148107@163.com': company['email'],
            '19812148107': company['phone'],
            '四川省成都市成华区建设路10号1栋2单元18楼1807号': company['address'],
            '蜀ICP备2025124836号-3': company['icp_number'],
            '18000000000': company['phone'],
            'admin@example.com': company['email'],
            '南京市江宁区秣陵街道双龙大道1222号': company['address'],
        }
        
        for old, new in replacements.items():
            content = content.replace(old, new)
        
        # 注意：不再更新时间戳，避免将时间戳错误插入到其他字段
        # 时间戳应该保持原样，或者使用PHP脚本在部署后更新
        
        # 保存更新后的SQL文件
        output_file = self.project_path / 'data' / 'njssedi.sql'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(content)

        logger.info(f"✓ EDI数据库已更新: {output_file}")
        print(f"✅ EDI数据库已更新: {output_file}")
        self.operations.append(f"更新EDI数据库: {output_file}")
    
    def _update_timestamps(self):
        """更新时间戳（已禁用，避免数据破坏）"""
        # 注意：不再在SQL文件中更新时间戳
        # 因为复杂的数据更新逻辑容易出错，可能将时间戳插入到错误的字段
        # 如需更新时间戳，请使用PHP脚本在部署后执行
        print(f"⚠️ 时间戳未更新（使用原数据时间戳）")
        print(f"💡 如需更新时间戳，请在部署后执行 PHP 脚本: data/update_timestamps.php")
        self.operations.append("时间戳保持原样（避免数据破坏）")
    
    def _generate_report(self):
        """生成套皮完成报告"""
        company = self.config['company']
        report = f"""# 网站套皮完成报告

**生成时间**: {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}
**操作来源**: {self.source_path}
**目标路径**: {self.project_path}

---

## 公司信息
- 公司名称：{company['name']}
- 备案号：{company['icp_number']}
- 备案URL：https://beian.miit.gov.cn/
- 地址：{company['address']}
- 电话：{company['phone']}
- 邮箱：{company['email']}

## 域名配置
- ICP域名：{self.config['domain']}
- ICP数据库：{self.config['icp_db_name']}
- ICP数据库用户：{self.config['icp_db_user']}
- EDI数据库：{self.config['edi_db_name']}
- EDI数据库用户：{self.config['edi_db_user']}

---

## 完成的操作
"""
        operations_list = ""
        for i, op in enumerate(self.operations, 1):
            operations_list += f"{i}. {op}\n"
        
        report += operations_list
        
        print(f"\n📋 生成报告已保存: {self.project_path / '套皮完成报告.md'}")
        
        # 生成Markdown格式报告
        report += f"""

---

## 注意事项

1. 建议在部署前在本地测试所有功能
2. 确保数据库连接配置正确
3. 如需更换数据库，请在MySQL中先创建对应数据库并导入数据
4. 建议在部署前备份原数据库
5. ⚠️ 数据库时间戳保持原样，避免因复杂的数据更新逻辑导致数据破坏
6. 如需更新时间戳，请在部署后执行 `data/update_timestamps.php` 脚本

---
生成工具：套皮自动化工具 v2.0
"""
        
        output_file = self.project_path / '套皮完成报告.md'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)


def load_config(config_file: str) -> Dict[str, Any]:
    """从JSON文件加载配置"""
    with open(config_file, 'r', encoding='utf-8') as f:
        return json.load(f)


def create_sample_config() -> str:
    """创建示例配置文件"""
    sample_config = {
        "source_dir": "E:/MulitiWorkFlow/companyProjects/开发中/南京星颂梦网络科技有限公司表演网文ICPEDI/ICPEDI",
        "target_dir": "E:/MulitiWorkFlow/companyProjects/开发中/新公司/ICPEDI",
        "company": {
            "name": "测试公司有限公司",
            "icp_number": "京ICP备12345678号-1",
            "icp_url": "https://beian.miit.gov.cn/",
            "address": "北京市朝阳区某某大厦",
            "phone": "010-12345678",
            "email": "test@example.com"
        },
        "domain": "testcompany.com",
        "icp_db_name": "testicp",
        "edi_db_name": "testedi",
        "icp_db_user": "testicp",
        "icp_db_pass": "testpass",
        "edi_db_user": "testedi",
        "edi_db_pass": "testpass",
        "logo_path": "E:/MulitiWorkFlow/companyProjects/开发中/南京星颂梦网络科技有限公司表演网文ICPEDI/ICPEDI/logo.png",
        "favicon_path": "E:/MulitiWorkFlow/companyProjects/开发中/南京星颂梦网络科技有限公司表演网文ICPEDI/ICPEDI/favicon.ico",
        "start_date": "2026-01-30"  # 可选，默认前3个工作日
    }
    
    output_file = Path(__file__).parent / 'sample_reskin_config.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(sample_config, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 示例配置文件已创建: {output_file}")
    return str(output_file)


def main():
    """命令行入口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='网站套皮自动化工具')
    parser.add_argument('config', type=str, help='配置文件路径（JSON格式）')
    parser.add_argument('--test', action='store_true', help='创建示例配置文件')
    
    args = parser.parse_args()
    
    # 创建示例配置
    if args.test:
        sample_config = create_sample_config()
        print(f"\n使用方法：python reskin_tool.py config.json")
        print(f"示例配置文件已生成: {sample_config}")
        return 0
    
    # 加载配置
    try:
        config = load_config(args.config)
    except FileNotFoundError:
        print(f"❌ 配置文件不存在: {args.config}")
        return 1
    except json.JSONDecodeError as e:
        print(f"❌ 配置文件格式错误: {e}")
        return 1
    
    # 创建套皮工具实例并执行
    tool = ReskinTool(config)
    success = tool.execute()
    
    return 0 if success else 1


if __name__ == '__main__':
    exit(main())
