#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统一项目生成框架测试脚本
演示如何使用统一项目生成框架
"""

import sys
from pathlib import Path

# 添加父目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from unified_generator import GeneratorFactory
from generators import WenWenPlatformGenerator, InfoPlatformGenerator


def test_factory():
    """测试工厂类"""
    print("=" * 60)
    print("测试1: 生成器工厂")
    print("=" * 60)
    
    # 获取支持的项目类型
    types = GeneratorFactory.get_supported_types()
    print(f"支持的项目类型: {types}")
    
    # 测试创建生成器
    for project_type in types:
        try:
            generator = GeneratorFactory.create_generator(project_type)
            print(f"✅ 成功创建 {project_type} 生成器: {generator.__class__.__name__}")
        except Exception as e:
            print(f"❌ 创建 {project_type} 生成器失败: {e}")
    
    print()


def test_wenwen_generator():
    """测试网文平台生成器"""
    print("=" * 60)
    print("测试2: 网文平台生成器")
    print("=" * 60)
    
    # 创建生成器
    generator = GeneratorFactory.create_generator('wenwen')
    print(f"生成器类型: {generator.__class__.__name__}")
    
    # 测试配置验证
    test_config = {
        'project_type': 'wenwen',
        'company': {
            'name': '测试公司',
            'icp_number': '京ICP备12345678号-1',
            'address': '北京市',
            'phone': '010-12345678',
            'email': 'test@test.com'
        },
        'wenwen_config': {
            'content_type': '网络表演'
        }
    }
    
    valid = generator.validate_config(test_config)
    print(f"配置验证: {'✅ 通过' if valid else '❌ 失败'}")
    
    print()


def test_info_generator():
    """测试信息发布平台生成器"""
    print("=" * 60)
    print("测试3: 信息发布平台生成器")
    print("=" * 60)
    
    # 创建生成器
    generator = GeneratorFactory.create_generator('info')
    print(f"生成器类型: {generator.__class__.__name__}")
    
    # 测试配置验证
    test_config = {
        'project_type': 'info',
        'company': {
            'name': '测试公司',
            'icp_number': '京ICP备12345678号-1',
            'address': '北京市',
            'phone': '010-12345678',
            'email': 'test@test.com'
        },
        'info_config': {
            'database': {
                'host': 'localhost',
                'name': 'testdb',
                'user': 'root',
                'password': ''
            }
        }
    }
    
    valid = generator.validate_config(test_config)
    print(f"配置验证: {'✅ 通过' if valid else '❌ 失败'}")
    
    print()


def test_generation():
    """测试实际生成（演示）"""
    print("=" * 60)
    print("测试4: 实际生成演示")
    print("=" * 60)
    
    # 创建测试配置
    config = {
        'project_type': 'wenwen',
        'company': {
            'name': '测试演示公司',
            'icp_number': '京ICP备99999999号-9',
            'address': '演示地址',
            'phone': '010-88888888',
            'email': 'demo@demo.com'
        },
        'wenwen_config': {
            'content_type': '网络表演',
            'video_source_dir': '',  # 空字符串表示使用示例数据
            'welcome_message': '欢迎来到演示平台',
            'pages': ['index', 'login', 'register']
        }
    }
    
    # 创建生成器
    generator = GeneratorFactory.create_generator('wenwen')
    
    # 验证配置
    if not generator.validate_config(config):
        print("❌ 配置验证失败")
        return
    
    print("✅ 配置验证通过")
    
    # 准备资源
    generator.prepare_resources(config)
    print("✅ 资源准备完成")
    
    # 生成项目
    output_dir = Path(__file__).parent / 'output' / 'test_project'
    result = generator.generate(config, str(output_dir))
    
    print(f"✅ 项目生成完成")
    print(f"   - 页面文件: {len(result.get('pages', []))} 个")
    print(f"   - 资源文件: {len(result.get('assets', []))} 个")
    print(f"   - 视频文件: {result.get('videos', 0)} 个")
    
    if result.get('errors'):
        print(f"   - 错误: {result['errors']}")
    
    print(f"   - 输出目录: {output_dir}")
    
    # 获取报告
    report = generator.get_report()
    if report:
        report_file = output_dir / '网站搭建完成报告.md'
        if report_file.exists():
            print(f"   - 生成报告: {report_file}")
    
    print()


def main():
    """主函数"""
    print("\n")
    print("╔" + "═" * 58 + "╗")
    print("║" + " " * 10 + "统一项目生成框架测试" + " " * 26 + "║")
    print("╚" + "═" * 58 + "╝")
    print()
    
    # 运行测试
    test_factory()
    test_wenwen_generator()
    test_info_generator()
    test_generation()
    
    print("=" * 60)
    print("✅ 所有测试完成！")
    print("=" * 60)
    print()
    print("提示：使用命令行工具生成完整项目：")
    print("  python unified_generator.py example_wenwen_config.json")
    print()


if __name__ == '__main__':
    main()
