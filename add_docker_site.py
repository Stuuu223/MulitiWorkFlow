#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速添加 Docker 站点
"""

from pathlib import Path
import sys


def add_site(company_name: str, domain: str):
    """添加新站点"""

    nginx_conf_dir = Path(r"E:\MulitiWorkFlow\nginx\conf.d")
    template = Path(r"E:\MulitiWorkFlow\add_site_template.conf")

    print(f"添加站点: {domain}")
    print(f"公司: {company_name}")

    # 读取模板
    with open(template, 'r', encoding='utf-8') as f:
        config = f.read()

    # 替换配置
    config = config.replace('YOUR_DOMAIN.com', domain)
    config = config.replace('YOUR_COMPANY', company_name)
    config = config.replace('YOUR_DOMAIN', domain)

    # 保存配置
    conf_file = nginx_conf_dir / f"{domain}.conf"
    with open(conf_file, 'w', encoding='utf-8') as f:
        f.write(config)

    print(f"✅ 配置已创建: {conf_file}")
    print(f"\n重启 Nginx 使配置生效:")
    print(f"  docker-compose restart nginx")


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("用法: python add_docker_site.py <公司名称> <域名>")
        print("示例: python add_docker_site.py '兴义市伟图智慧科技有限公司' 'xyweitu.com'")
        sys.exit(1)

    company_name = sys.argv[1]
    domain = sys.argv[2]

    add_site(company_name, domain)