#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据验证工具
验证数据完整性和格式正确性
"""

import json
import re
from pathlib import Path


class DataValidator:
    """数据验证器"""

    def __init__(self, schema=None):
        self.schema = schema or self.default_schema()

    def default_schema(self):
        """默认数据模式"""
        return {
            'required_fields': ['title', 'content'],
            'optional_fields': ['phone', 'email', 'address', 'url', 'image_url'],
            'field_types': {
                'title': 'string',
                'content': 'string',
                'phone': 'string',
                'email': 'string',
                'address': 'string',
                'url': 'string',
                'image_url': 'string'
            },
            'field_patterns': {
                'phone': r'1[3-9]\d{9}|0\d{2,3}-?\d{7,8}',
                'email': r'^[\w\.-]+@[\w\.-]+\.\w+$',
                'url': r'^https?://[\w\.-]+(?:/[\w\.-]*)*$'
            }
        }

    def validate_field_type(self, field_name, value):
        """验证字段类型"""
        expected_type = self.schema['field_types'].get(field_name, 'string')

        if expected_type == 'string':
            return isinstance(value, str)

        return True

    def validate_field_pattern(self, field_name, value):
        """验证字段格式"""
        if field_name not in self.schema['field_patterns']:
            return True

        pattern = self.schema['field_patterns'][field_name]
        return re.match(pattern, str(value)) is not None

    def validate_record(self, record, index=None):
        """验证单条记录"""
        issues = []

        # 检查必填字段
        for field in self.schema['required_fields']:
            if field not in record:
                issues.append(f"缺少必填字段: {field}")
            elif not record[field]:
                issues.append(f"必填字段为空: {field}")

        # 检查字段类型
        for field_name, field_value in record.items():
            if field_name in self.schema['field_types']:
                if not self.validate_field_type(field_name, field_value):
                    issues.append(f"字段类型错误: {field_name}")

        # 检查字段格式
        for field_name, field_value in record.items():
            if field_name in self.schema['field_patterns'] and field_value:
                if not self.validate_field_pattern(field_name, field_value):
                    issues.append(f"字段格式错误: {field_name} = {field_value}")

        # 检查字段长度
        if 'title' in record and len(record['title']) > 100:
            issues.append("标题过长（超过100字符）")

        if 'content' in record and len(record['content']) < 10:
            issues.append("内容过短（少于10字符）")

        return {
            'index': index,
            'valid': len(issues) == 0,
            'issues': issues,
            'record': record
        }

    def validate_file(self, file_path):
        """验证数据文件"""
        file_path_obj = Path(file_path)

        if not file_path_obj.exists():
            print(f"❌ 文件不存在: {file_path}")
            return None

        # 读取文件
        try:
            with open(file_path_obj, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except Exception as e:
            print(f"❌ 读取文件失败: {e}")
            return None

        # 验证数据
        if isinstance(data, list):
            results = [self.validate_record(record, i) for i, record in enumerate(data)]
        else:
            results = [self.validate_record(data, 0)]

        # 统计结果
        total = len(results)
        valid = sum(1 for r in results if r['valid'])
        invalid = total - valid

        print(f"📊 验证结果:")
        print(f"   - 总记录: {total}")
        print(f"   - 有效记录: {valid}")
        print(f"   - 问题记录: {invalid}")

        if invalid > 0:
            print(f"\n❌ 发现问题:")
            for result in results:
                if not result['valid']:
                    print(f"\n记录 #{result['index']}:")
                    for issue in result['issues']:
                        print(f"  - {issue}")

        return results

    def generate_report(self, validation_results, output_file):
        """生成验证报告"""
        if not validation_results:
            return False

        total = len(validation_results)
        valid = sum(1 for r in validation_results if r['valid'])
        invalid = total - valid

        report = {
            'summary': {
                'total': total,
                'valid': valid,
                'invalid': invalid,
                'valid_rate': f"{(valid/total*100):.2f}%" if total > 0 else "0%"
            },
            'issues': []
        }

        for result in validation_results:
            if not result['valid']:
                report['issues'].append({
                    'index': result['index'],
                    'issues': result['issues'],
                    'record': result['record']
                })

        # 保存报告
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

        print(f"\n✅ 验证报告已保存: {output_path.absolute()}")

        return True


def main():
    """命令行入口"""
    import sys

    if len(sys.argv) < 2:
        print("使用方法: python validate-data.py <data_file> [report_file]")
        print("\n示例:")
        print("  python validate-data.py data.json")
        print("  python validate-data.py data.json validation_report.json")
        return

    data_file = sys.argv[1]
    report_file = sys.argv[2] if len(sys.argv) > 2 else 'validation_report.json'

    validator = DataValidator()
    results = validator.validate_file(data_file)

    if results:
        validator.generate_report(results, report_file)


if __name__ == '__main__':
    main()