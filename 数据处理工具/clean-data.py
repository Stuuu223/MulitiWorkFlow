#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据清洗工具
清洗采集的数据，去除无效信息和敏感内容
"""

import json
import re
from pathlib import Path


class DataCleaner:
    """数据清洗器"""

    def __init__(self, config=None):
        self.config = config or {}

        # 敏感词列表
        self.sensitive_words = self.config.get('sensitive_words', [
            '诈骗', '赌博', '色情', '暴力', '违法', '犯罪'
        ])

        # 需要移除的域名
        self.blocked_domains = self.config.get('blocked_domains', [
            'example.com', 'test.com'
        ])

    def remove_html_tags(self, text):
        """移除HTML标签"""
        if not text:
            return text

        # 移除HTML标签但保留文本
        clean = re.sub(r'<[^>]+>', '', text)
        # 移除多余空白
        clean = re.sub(r'\s+', ' ', clean).strip()

        return clean

    def check_sensitive_content(self, text):
        """检查敏感内容"""
        if not text:
            return False

        for word in self.sensitive_words:
            if word in text:
                return True

        return False

    def remove_sensitive_content(self, text):
        """移除敏感内容"""
        if not text:
            return text

        result = text
        for word in self.sensitive_words:
            result = result.replace(word, '*' * len(word))

        return result

    def clean_url(self, url):
        """清洗URL"""
        if not url:
            return url

        # 检查是否包含被屏蔽的域名
        for domain in self.blocked_domains:
            if domain in url:
                return None

        return url

    def clean_phone_number(self, phone):
        """清洗电话号码"""
        if not phone:
            return phone

        # 提取有效电话号码
        # 手机号
        mobile = re.search(r'1[3-9]\d{9}', phone)
        if mobile:
            return mobile.group()

        # 座机号
        landline = re.search(r'0\d{2,3}-?\d{7,8}', phone)
        if landline:
            return landline.group()

        return phone

    def clean_email(self, email):
        """清洗邮箱"""
        if not email:
            return email

        # 验证邮箱格式
        if re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
            return email

        return None

    def validate_data(self, data):
        """验证数据完整性"""
        issues = []

        # 检查必填字段
        required_fields = ['title', 'content']
        for field in required_fields:
            if field not in data or not data[field]:
                issues.append(f"缺少必填字段: {field}")

        # 检查敏感内容
        if 'content' in data and self.check_sensitive_content(data['content']):
            issues.append("内容包含敏感词")

        # 检查联系方式
        if 'phone' in data:
            phone = self.clean_phone_number(data['phone'])
            if not phone:
                issues.append("无效的电话号码")

        if 'email' in data:
            email = self.clean_email(data['email'])
            if not email:
                issues.append("无效的邮箱地址")

        return issues

    def clean_record(self, record):
        """清洗单条记录"""
        cleaned = record.copy()

        # 清洗文本字段
        if 'title' in cleaned:
            cleaned['title'] = self.remove_html_tags(cleaned['title']).strip()

        if 'content' in cleaned:
            # 移除敏感内容
            content = self.remove_sensitive_content(cleaned['content'])
            # 移除HTML标签
            content = self.remove_html_tags(content)
            cleaned['content'] = content.strip()

        # 清洗URL
        if 'url' in cleaned:
            cleaned['url'] = self.clean_url(cleaned['url'])

        if 'image_url' in cleaned:
            cleaned['image_url'] = self.clean_url(cleaned['image_url'])

        # 清洗联系方式
        if 'phone' in cleaned:
            cleaned['phone'] = self.clean_phone_number(cleaned['phone'])

        if 'email' in cleaned:
            cleaned['email'] = self.clean_email(cleaned['email'])

        # 验证数据
        issues = self.validate_data(cleaned)
        if issues:
            cleaned['_validation_issues'] = issues

        return cleaned

    def process_file(self, input_file, output_file):
        """处理数据文件"""
        input_path = Path(input_file)
        output_path = Path(output_file)

        if not input_path.exists():
            print(f"❌ 文件不存在: {input_file}")
            return False

        # 读取文件
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except Exception as e:
            print(f"❌ 读取文件失败: {e}")
            return False

        # 处理数据
        if isinstance(data, list):
            cleaned_data = [self.clean_record(record) for record in data]
        else:
            cleaned_data = self.clean_record(data)

        # 创建输出目录
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # 保存文件
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(cleaned_data, f, indent=2, ensure_ascii=False)

            print(f"✅ 清洗完成: {input_path} -> {output_path}")

            # 统计信息
            if isinstance(cleaned_data, list):
                total = len(cleaned_data)
                valid = sum(1 for item in cleaned_data if '_validation_issues' not in item)
                print(f"   - 总记录: {total}")
                print(f"   - 有效记录: {valid}")
                print(f"   - 问题记录: {total - valid}")

            return True
        except Exception as e:
            print(f"❌ 保存文件失败: {e}")
            return False


def main():
    """命令行入口"""
    import sys

    if len(sys.argv) < 3:
        print("使用方法: python clean-data.py <input_file> <output_file> [config_file]")
        print("\n示例:")
        print("  python clean-data.py data.json cleaned.json")
        print("  python clean-data.py data.json cleaned.json config.json")
        print("\n配置文件格式:")
        print(json.dumps({
            "sensitive_words": ["敏感词1", "敏感词2"],
            "blocked_domains": ["domain1.com", "domain2.com"]
        }, indent=2, ensure_ascii=False))
        return

    input_file = sys.argv[1]
    output_file = sys.argv[2]
    config_file = sys.argv[3] if len(sys.argv) > 3 else None

    config = {}
    if config_file:
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)

    cleaner = DataCleaner(config)
    cleaner.process_file(input_file, output_file)


if __name__ == '__main__':
    main()