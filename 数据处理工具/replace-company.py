#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
公司信息替换工具
批量替换数据中的公司信息，清洗其他公司的信息
"""

import json
import re
from pathlib import Path


class CompanyReplacer:
    """公司信息替换器"""

    def __init__(self, company_config):
        """
        初始化

        Args:
            company_config: 公司配置字典或JSON文件路径
        """
        if isinstance(company_config, str):
            with open(company_config, 'r', encoding='utf-8') as f:
                self.company = json.load(f)
        else:
            self.company = company_config

        # 获取公司信息
        self.company_name = self.company.get('company_name', '')
        self.old_companies = self.company.get('old_companies', [])
        self.contact_name = self.company.get('contact_name', '')
        self.contact_phone = self.company.get('contact_phone', '')
        self.contact_email = self.company.get('contact_email', '')
        self.address = self.company.get('address', '')

    def replace_in_text(self, text):
        """在文本中替换公司信息"""
        if not text:
            return text

        result = text

        # 替换公司名称
        for old_name in self.old_companies:
            # 使用正则表达式，匹配各种大小写和变体
            pattern = re.compile(re.escape(old_name), re.IGNORECASE)
            result = pattern.sub(self.company_name, result)

        # 替换联系方式
        if self.contact_name:
            result = re.sub(r'联系人[：:]\s*[\u4e00-\u9fa5]+', f'联系人：{self.contact_name}', result)
            result = re.sub(r'联系人[：:]\s*[A-Za-z0-9]+', f'联系人：{self.contact_name}', result)

        if self.contact_phone:
            # 替换手机号
            result = re.sub(r'1[3-9]\d{9}', self.contact_phone, result)
            # 替换座机号
            result = re.sub(r'0\d{2,3}-\d{7,8}', self.contact_phone, result)

        if self.contact_email:
            # 替换邮箱
            result = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', self.contact_email, result)

        return result

    def replace_in_json(self, data):
        """在JSON数据中替换"""
        if isinstance(data, dict):
            return {key: self.replace_in_json(value) for key, value in data.items()}
        elif isinstance(data, list):
            return [self.replace_in_json(item) for item in data]
        elif isinstance(data, str):
            return self.replace_in_text(data)
        else:
            return data

    def clean_company_mentions(self, text):
        """清洗其他公司提及"""
        if not text:
            return text

        result = text

        # 移除其他公司名称
        for old_name in self.old_companies:
            # 移除包含公司名的句子
            pattern = re.compile(r'[^。！？\n]*' + re.escape(old_name) + r'[^。！？\n]*[。！？\n]?', re.IGNORECASE)
            result = pattern.sub('', result)

        # 移除其他公司相关的关键词
        company_keywords = ['本公司', '我司', '我们公司', '我们的公司']
        for keyword in company_keywords:
            result = result.replace(keyword, '')

        return result.strip()

    def process_data_file(self, input_file, output_file):
        """处理数据文件"""
        input_path = Path(input_file)
        output_path = Path(output_file)

        if not input_path.exists():
            print(f"❌ 文件不存在: {input_file}")
            return False

        # 读取文件
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                if input_path.suffix == '.json':
                    data = json.load(f)
                    processed_data = self.replace_in_json(data)
                else:
                    data = f.read()
                    processed_data = self.replace_in_text(data)
        except Exception as e:
            print(f"❌ 读取文件失败: {e}")
            return False

        # 创建输出目录
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # 保存文件
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                if input_path.suffix == '.json':
                    json.dump(processed_data, f, indent=2, ensure_ascii=False)
                else:
                    f.write(processed_data)

            print(f"✅ 处理完成: {input_path} -> {output_path}")
            return True
        except Exception as e:
            print(f"❌ 保存文件失败: {e}")
            return False

    def process_directory(self, input_dir, output_dir, extensions=['.json', '.txt', '.html', '.php', '.sql']):
        """批量处理目录中的文件"""
        input_path = Path(input_dir)
        output_path = Path(output_dir)

        if not input_path.exists():
            print(f"❌ 目录不存在: {input_dir}")
            return

        print(f"🚀 开始处理目录: {input_dir}")

        count = 0
        for file_path in input_path.rglob('*'):
            if file_path.is_file() and file_path.suffix in extensions:
                # 计算相对路径
                relative_path = file_path.relative_to(input_path)
                output_file = output_path / relative_path

                if self.process_data_file(file_path, output_file):
                    count += 1

        print(f"✅ 共处理 {count} 个文件")
        print(f"   - 输出目录: {output_path.absolute()}")


def main():
    """命令行入口"""
    import sys

    if len(sys.argv) < 3:
        print("使用方法: python replace-company.py <company_config> <input_file_or_dir> [output_file_or_dir]")
        print("\n示例:")
        print("  # 处理单个文件")
        print("  python replace-company.py company.json data.json output.json")
        print("\n  # 批量处理目录")
        print("  python replace-company.py company.json ./data ./output")
        print("\n公司配置格式:")
        print(json.dumps({
            "company_name": "目标公司名称",
            "old_companies": ["旧公司1", "旧公司2"],
            "contact_name": "联系人姓名",
            "contact_phone": "联系电话",
            "contact_email": "电子邮箱",
            "address": "公司地址"
        }, indent=2, ensure_ascii=False))
        return

    company_config = sys.argv[1]
    input_path = sys.argv[2]
    output_path = sys.argv[3] if len(sys.argv) > 3 else 'output'

    replacer = CompanyReplacer(company_config)

    input_path_obj = Path(input_path)
    if input_path_obj.is_dir():
        replacer.process_directory(input_path, output_path)
    else:
        replacer.process_data_file(input_path, output_path)


if __name__ == '__main__':
    main()
