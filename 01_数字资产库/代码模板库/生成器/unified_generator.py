#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统一项目生成器
整合网文/ICP/EDI生成器，提供统一的配置接口
"""

import argparse
import json
from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Tuple


# ====================================
# 配置管理器
# ====================================

class ConfigValidator:
    """配置验证器"""
    
    @staticmethod
    def validate_common_config(config: dict) -> tuple[bool, str]:
        """验证通用配置"""
        # 必填字段
        required_fields = ['project_type', 'company']
        for field in required_fields:
            if field not in config:
                return False, f"缺少必填字段: {field}"
        
        # 验证项目类型
        valid_types = ['wenwen', 'info', 'manga']
        if config['project_type'] not in valid_types:
            return False, f"不支持的项目类型: {config['project_type']}"
        
        return True, ""
    
    @staticmethod
    def validate_wenwen_config(config: dict) -> tuple[bool, str]:
        """验证网文平台配置"""
        if 'wenwen_config' not in config:
            return False, "缺少 wenwen_config 配置"
        
        wenwen_config = config['wenwen_config']
        
        if 'content_type' not in wenwen_config:
            return False, "wenwen_config 缺少 content_type"
        
        return True, ""
    
    @staticmethod
    def validate_info_config(config: dict) -> tuple[bool, str]:
        """验证信息发布平台配置"""
        if 'info_config' not in config:
            return False, "缺少 info_config 配置"
        
        info_config = config['info_config']
        
        if 'database' not in info_config:
            return False, "info_config 缺少 database"
        
        db_config = info_config['database']
        required_db_fields = ['host', 'name', 'user']
        for field in required_db_fields:
            if field not in db_config:
                return False, f"database 缺少 {field}"
        
        return True, ""


class ConfigManager:
    """配置管理器"""
    
    def __init__(self, config_path: str = None):
        self.config = {}
        self.validator = ConfigValidator()
        if config_path:
            self.load(config_path)
    
    def load(self, config_path: str) -> None:
        """加载配置文件"""
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = json.load(f)
    
    def validate(self) -> tuple[bool, str]:
        """验证配置"""
        # 验证通用配置
        valid, msg = self.validator.validate_common_config(self.config)
        if not valid:
            return False, msg
        
        # 验证特定类型配置
        project_type = self.config.get('project_type')
        if project_type == 'wenwen':
            return self.validator.validate_wenwen_config(self.config)
        elif project_type == 'info':
            return self.validator.validate_info_config(self.config)
        
        return True, ""
    
    def get(self, key: str, default=None):
        """获取配置值"""
        return self.config.get(key, default)
    
    def get_nested(self, *keys, default=None):
        """获取嵌套配置值"""
        value = self.config
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        return value


# ====================================
# 模板引擎
# ====================================

class TemplateEngine:
    """模板引擎"""
    
    def __init__(self):
        self.templates = {}
    
    def load_template(self, template_path: str) -> str:
        """加载模板文件"""
        path = Path(template_path)
        if not path.exists():
            raise FileNotFoundError(f"模板文件不存在: {template_path}")
        
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    
    def render(self, template: str, context: dict) -> str:
        """渲染模板"""
        result = template
        for key, value in context.items():
            placeholder = f'{{{{{key}}}}}'
            result = result.replace(placeholder, str(value))
        return result
    
    def render_file(self, template_path: str, context: dict, output_path: str) -> None:
        """渲染模板文件"""
        template = self.load_template(template_path)
        content = self.render(template, context)
        
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output, 'w', encoding='utf-8') as f:
            f.write(content)


# ====================================
# 基础生成器接口
# ====================================

class BaseGenerator(ABC):
    """生成器基类"""
    
    def __init__(self):
        self.config_manager = None
        self.template_engine = TemplateEngine()
        self.project_path = None
    
    def load_config(self, config_path: str) -> None:
        """加载配置"""
        self.config_manager = ConfigManager(config_path)
    
    def validate_config(self, config: dict) -> bool:
        """验证配置"""
        validator = ConfigValidator()
        valid, _ = validator.validate_common_config(config)
        return valid
    
    @abstractmethod
    def prepare_resources(self, config: dict) -> None:
        """准备资源文件"""
        pass
    
    @abstractmethod
    def generate(self, config: dict, output_dir: str) -> dict:
        """生成项目"""
        pass
    
    @abstractmethod
    def get_report(self) -> str:
        """获取生成报告"""
        pass


# ====================================
# 生成器工厂
# ====================================

class GeneratorFactory:
    """生成器工厂"""
    
    _generators = {}
    
    @classmethod
    def register(cls, project_type: str, generator_class):
        """注册生成器"""
        cls._generators[project_type] = generator_class
    
    @classmethod
    def create_generator(cls, project_type: str) -> BaseGenerator:
        """创建生成器实例"""
        generator_class = cls._generators.get(project_type)
        if not generator_class:
            raise ValueError(f"不支持的项目类型: {project_type}")
        return generator_class()
    
    @classmethod
    def get_supported_types(cls) -> list:
        """获取支持的项目类型"""
        return list(cls._generators.keys())


# ====================================
# 命令行入口
# ====================================

def main():
    """命令行入口"""
    # 导入具体生成器实现，注册到工厂
    try:
        from generators import WenWenPlatformGenerator, InfoPlatformGenerator
        GeneratorFactory.register('wenwen', WenWenPlatformGenerator)
        GeneratorFactory.register('info', InfoPlatformGenerator)
    except ImportError:
        pass
    
    parser = argparse.ArgumentParser(description='统一项目生成器')
    parser.add_argument('config', type=str, help='配置文件路径')
    parser.add_argument('-o', '--output', type=str, default='./output', help='输出目录')
    parser.add_argument('-t', '--type', type=str, help='项目类型（自动从配置读取）')
    parser.add_argument('--validate-only', action='store_true', help='仅验证配置')
    parser.add_argument('--list-types', action='store_true', help='列出支持的项目类型')
    
    args = parser.parse_args()
    
    # 列出支持的项目类型
    if args.list_types:
        print("支持的项目类型:")
        for project_type in GeneratorFactory.get_supported_types():
            print(f"  - {project_type}")
        return 0
    
    # 加载配置
    try:
        with open(args.config, 'r', encoding='utf-8') as f:
            config = json.load(f)
    except FileNotFoundError:
        print(f"❌ 配置文件不存在: {args.config}")
        return 1
    except json.JSONDecodeError as e:
        print(f"❌ 配置文件格式错误: {e}")
        return 1
    
    # 获取项目类型
    project_type = args.type or config.get('project_type')
    if not project_type:
        print("❌ 未指定项目类型，请使用 -t 参数或在配置文件中指定 project_type")
        return 1
    
    # 验证配置
    config_manager = ConfigManager()
    config_manager.config = config
    valid, msg = config_manager.validate()
    if not valid:
        print(f"❌ 配置验证失败: {msg}")
        return 1
    
    if args.validate_only:
        print("✅ 配置验证通过")
        return 0
    
    # 创建生成器
    try:
        generator = GeneratorFactory.create_generator(project_type)
    except ValueError as e:
        print(f"❌ {e}")
        return 1
    
    # 生成项目
    print(f"🚀 开始生成 {project_type} 项目...")
    print(f"📁 输出目录: {args.output}")
    
    try:
        result = generator.generate(config, args.output)
        
        # 输出结果
        if result.get('errors'):
            print(f"❌ 生成失败:")
            for error in result['errors']:
                print(f"   - {error}")
            return 1
        
        print(f"✅ 项目生成成功！")
        
        pages = result.get('pages', result.get('files', []))
        videos = result.get('videos', 0)
        assets = result.get('assets', result.get('files', []))
        
        print(f"📄 生成文件: {len(pages)} 个")
        if videos > 0:
            print(f"🎬 处理视频: {videos} 个")
        if assets:
            print(f"🎨 资源文件: {len(assets)} 个")
        
        # 输出报告
        report = generator.get_report()
        report_path = Path(args.output) / '完成报告.md'
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"📋 生成报告: {report_path}")
        
    except Exception as e:
        print(f"❌ 生成过程出错: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == '__main__':
    exit(main())