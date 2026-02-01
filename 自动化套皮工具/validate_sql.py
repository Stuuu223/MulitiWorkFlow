#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
SQL文件验证工具
在导入数据库前检查常见错误，避免导入失败
"""

import re
import sys
import json
from pathlib import Path
from typing import List, Dict, Tuple


class SQLValidator:
    """SQL验证器"""

    def __init__(self):
        self.errors = []
        self.warnings = []
        self.fixes = []

    def validate_file(self, sql_file: str) -> Dict:
        """
        验证SQL文件

        Args:
            sql_file: SQL文件路径

        Returns:
            验证结果字典
        """
        print(f"🔍 验证SQL文件: {sql_file}\n")

        if not Path(sql_file).exists():
            self.errors.append(f"文件不存在: {sql_file}")
            return self._get_result()

        # 读取文件
        try:
            with open(sql_file, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            self.errors.append(f"读取文件失败: {e}")
            return self._get_result()

        # 执行检查
        self._check_decimal_fields(content, sql_file)
        self._check_user_id_type(content, sql_file)
        self._check_data_size(content, sql_file)
        self._check_primary_key_conflicts(content, sql_file)
        self._check_charset(content, sql_file)

        return self._get_result()

    def _check_decimal_fields(self, content: str, sql_file: str):
        """检查decimal字段定义"""
        print("📊 检查decimal字段定义...")

        # 查找所有decimal定义
        pattern = r'decimal\((\d+),\s*(\d+)\)'
        matches = re.finditer(pattern, content)

        for match in matches:
            precision = int(match.group(1))
            scale = int(match.group(2))

            # 检查scale是否过大（超过100可能是时间戳错误）
            if scale > 10:
                line_num = content[:match.start()].count('\n') + 1
                error_msg = f"第{line_num}行: decimal({precision}, {scale}) - scale值过大，可能是时间戳错误"
                self.errors.append(error_msg)
                self.fixes.append({
                    'file': sql_file,
                    'line': line_num,
                    'error': error_msg,
                    'fix': f"decimal({precision}, 2)"  # 修复建议
                })

        print(f"  ✅ 发现 {len(self.fixes)} 个需要修复的decimal字段\n")

    def _check_user_id_type(self, content: str, sql_file: str):
        """检查user_id字段类型"""
        print("📊 检查user_id字段类型...")

        # 查找user_id字段定义
        pattern = r'`user_id`\s+(\w+)\s*(\(\d+\))?\s*unsigned'
        matches = re.finditer(pattern, content)

        for match in matches:
            field_type = match.group(1)

            # 检查是否是mediumint
            if 'mediumint' in field_type.lower():
                line_num = content[:match.start()].count('\n') + 1
                error_msg = f"第{line_num}行: user_id使用mediumint，最大值16777215，可能不够"
                self.warnings.append(error_msg)
                self.fixes.append({
                    'file': sql_file,
                    'line': line_num,
                    'error': error_msg,
                    'fix': "int(10) unsigned"  # 修复建议
                })

        print(f"  ✅ 发现 {len([f for f in self.fixes if 'user_id' in f.get('error', '')])} 个需要修复的user_id字段\n")

    def _check_data_size(self, content: str, sql_file: str):
        """检查数据大小是否超限"""
        print("📊 检查数据大小...")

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
                    error_msg = f"第{line_num}行: 值{value}超过mediumint最大值16777215"
                    self.errors.append(error_msg)

        print(f"  ✅ 检查完成\n")

    def _check_primary_key_conflicts(self, content: str, sql_file: str):
        """检查主键冲突"""
        print("📊 检查主键冲突...")

        # 查找CREATE TABLE语句
        pattern = r'CREATE TABLE.*?ENGINE=.*?;'
        table_definitions = re.findall(pattern, content, re.IGNORECASE | re.DOTALL)

        for table_def in table_definitions:
            # 检查是否有AUTO_INCREMENT的初始值设置
            if 'AUTO_INCREMENT=' in table_def:
                match = re.search(r'AUTO_INCREMENT=(\d+)', table_def)
                if match:
                    initial_value = int(match.group(1))
                    if initial_value > 16777215 and 'mediumint' in table_def:
                        table_name_match = re.search(r'CREATE TABLE\s+`?(\w+)`?', table_def)
                        if table_name_match:
                            table_name = table_name_match.group(1)
                            error_msg = f"表 {table_name}: AUTO_INCREMENT初始值{initial_value}超过mediumint最大值"
                            self.errors.append(error_msg)

        print(f"  ✅ 检查完成\n")

    def _check_charset(self, content: str, sql_file: str):
        """检查字符集设置"""
        print("📊 检查字符集设置...")

        # 检查是否有字符集设置
        if 'CHARSET' not in content and 'charset' not in content:
            self.warnings.append("未找到字符集设置，建议使用utf8mb4")

        # 检查是否使用utf8mb4
        if 'CHARSET=utf8' in content or 'charset=utf8' in content:
            self.warnings.append("使用utf8字符集，建议升级到utf8mb4以支持emoji")

        print(f"  ✅ 检查完成\n")

    def _get_result(self) -> Dict:
        """获取验证结果"""
        return {
            'errors': self.errors,
            'warnings': self.warnings,
            'fixes': self.fixes,
            'total_errors': len(self.errors),
            'total_warnings': len(self.warnings),
            'can_import': len(self.errors) == 0
        }


def print_result(result: Dict):
    """打印验证结果"""
    print("=" * 60)
    print("📋 验证结果")
    print("=" * 60)

    if result['can_import']:
        print("✅ SQL文件验证通过，可以安全导入！\n")
    else:
        print(f"❌ 发现 {result['total_errors']} 个错误，需要修复后才能导入！\n")

    # 打印错误
    if result['errors']:
        print("🔴 错误列表:")
        for i, error in enumerate(result['errors'], 1):
            print(f"  {i}. {error}")
        print()

    # 打印警告
    if result['warnings']:
        print("🟡 警告列表:")
        for i, warning in enumerate(result['warnings'], 1):
            print(f"  {i}. {warning}")
        print()

    # 打印修复建议
    if result['fixes']:
        print("🔧 修复建议:")
        for i, fix in enumerate(result['fixes'], 1):
            print(f"  {i}. {fix['error']}")
            print(f"     修复: {fix['fix']}")
            print(f"     文件: {fix['file']}:{fix['line']}")
            print()


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("用法: python validate_sql.py <sql_file>")
        print("\n示例:")
        print("  python validate_sql.py data/njssicp.sql")
        print("  python validate_sql.py data/njssedi.sql")
        sys.exit(1)

    sql_file = sys.argv[1]

    # 创建验证器
    validator = SQLValidator()

    # 验证文件
    result = validator.validate_file(sql_file)

    # 打印结果
    print_result(result)

    # 保存结果到JSON
    result_file = sql_file.replace('.sql', '_validation_result.json')
    with open(result_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"✅ 验证结果已保存到: {result_file}")

    # 返回退出码
    sys.exit(0 if result['can_import'] else 1)


if __name__ == '__main__':
    main()
