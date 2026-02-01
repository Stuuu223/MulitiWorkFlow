#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统一数据采集工具
支持猪八戒、58同城、马蜂窝等网站的数据采集
"""

import requests
from bs4 import BeautifulSoup
import json
import time
import random
from abc import ABC, abstractmethod
from typing import Dict, List, Any
from datetime import datetime
from pathlib import Path


# ====================================
# 请求配置
# ====================================

class RequestConfig:
    """请求配置"""
    
    # User-Agent 池
    USER_AGENTS = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
    ]
    
    @classmethod
    def get_headers(cls) -> Dict[str, str]:
        """获取随机请求头"""
        return {
            'User-Agent': random.choice(cls.USER_AGENTS),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
        }


# ====================================
# 基础采集器
# ====================================

class BaseCrawler(ABC):
    """采集器基类"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.session = requests.Session()
        self.session.headers.update(RequestConfig.get_headers())
        self.delay_range = (1, 3)
    
    def _random_delay(self) -> None:
        """随机延迟"""
        delay = random.uniform(*self.delay_range)
        time.sleep(delay)
    
    def _get_page(self, url: str, timeout: int = 30) -> str:
        """获取页面内容"""
        try:
            response = self.session.get(url, timeout=timeout)
            response.raise_for_status()
            response.encoding = response.apparent_encoding
            return response.text
        except requests.RequestException as e:
            print(f"❌ 请求失败: {url} - {e}")
            return ""
    
    @abstractmethod
    def crawl(self, start_page: int = 1, max_pages: int = 10) -> List[Dict[str, Any]]:
        """采集数据"""
        pass
    
    @abstractmethod
    def parse_page(self, html: str) -> List[Dict[str, Any]]:
        """解析页面"""
        pass


# ====================================
# 猪八戒采集器
# ====================================

class ZhuBaJieCrawler(BaseCrawler):
    """猪八戒数据采集器"""
    
    BASE_URL = "https://www.zbj.com"
    SEM_URL = "https://www.zbj.com/sem/index?pmcode=137535808"
    
    def crawl(self, start_page: int = 1, max_pages: int = 10) -> List[Dict[str, Any]]:
        """采集猪八戒数据"""
        print(f"🚀 开始采集猪八戒数据（{start_page}-{start_page+max_pages-1}页）...")
        
        all_data = []
        for page in range(start_page, start_page + max_pages):
            print(f"📄 正在采集第 {page} 页...")
            
            url = f"{self.SEM_URL}&page={page}"
            html = self._get_page(url)
            
            if not html:
                continue
            
            data = self.parse_page(html)
            all_data.extend(data)
            
            self._random_delay()
        
        print(f"✅ 采集完成，共获取 {len(all_data)} 条数据")
        return all_data
    
    def parse_page(self, html: str) -> List[Dict[str, Any]]:
        """解析猪八戒页面"""
        soup = BeautifulSoup(html, 'html.parser')
        items = []
        
        # 猪八戒商品列表（需要根据实际页面结构调整）
        product_list = soup.select('.service-card, .task-card')
        
        for item in product_list:
            try:
                data = {
                    'platform': '猪八戒',
                    'title': item.select_one('.title, .service-name').get_text(strip=True) if item.select_one('.title, .service-name') else '',
                    'price': item.select_one('.price, .amount').get_text(strip=True) if item.select_one('.price, .amount') else '',
                    'description': item.select_one('.desc, .service-desc').get_text(strip=True) if item.select_one('.desc, .service-desc') else '',
                    'url': item.select_one('a')['href'] if item.select_one('a') else '',
                    'company': item.select_one('.company, .shop-name').get_text(strip=True) if item.select_one('.company, .shop-name') else '',
                    'crawl_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                items.append(data)
            except Exception as e:
                print(f"⚠️ 解析失败: {e}")
                continue
        
        return items


# ====================================
# 58同城采集器
# ====================================

class WuBaTongCrawler(BaseCrawler):
    """58同城数据采集器"""
    
    BASE_URL = "https://zh.58.com"
    
    def crawl(self, start_page: int = 1, max_pages: int = 10, category: str = 'all') -> List[Dict[str, Any]]:
        """采集58同城数据"""
        print(f"🚀 开始采集58同城数据（{category}，{start_page}-{start_page+max_pages-1}页）...")
        
        all_data = []
        for page in range(start_page, start_page + max_pages):
            print(f"📄 正在采集第 {page} 页...")
            
            url = f"{self.BASE_URL}/{category}/pn{page}/"
            html = self._get_page(url)
            
            if not html:
                continue
            
            data = self.parse_page(html)
            all_data.extend(data)
            
            self._random_delay()
        
        print(f"✅ 采集完成，共获取 {len(all_data)} 条数据")
        return all_data
    
    def parse_page(self, html: str) -> List[Dict[str, Any]]:
        """解析58同城页面"""
        soup = BeautifulSoup(html, 'html.parser')
        items = []
        
        # 58同城信息列表（需要根据实际页面结构调整）
        info_list = soup.select('.list-item, .info-item')
        
        for item in info_list:
            try:
                data = {
                    'platform': '58同城',
                    'title': item.select_one('.title, .info-title').get_text(strip=True) if item.select_one('.title, .info-title') else '',
                    'price': item.select_one('.price, .price-tag').get_text(strip=True) if item.select_one('.price, .price-tag') else '',
                    'area': item.select_one('.area, .location').get_text(strip=True) if item.select_one('.area, .location') else '',
                    'description': item.select_one('.desc, .info-desc').get_text(strip=True) if item.select_one('.desc, .info-desc') else '',
                    'url': item.select_one('a')['href'] if item.select_one('a') else '',
                    'crawl_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                items.append(data)
            except Exception as e:
                print(f"⚠️ 解析失败: {e}")
                continue
        
        return items


# ====================================
# 数据保存器
# ====================================

class DataSaver:
    """数据保存器"""
    
    @staticmethod
    def save_json(data: List[Dict[str, Any]], output_file: str) -> None:
        """保存为JSON格式"""
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"💾 数据已保存到: {output_file}")
    
    @staticmethod
    def deduplicate(data: List[Dict[str, Any]], key: str = 'url') -> List[Dict[str, Any]]:
        """去重"""
        seen = set()
        unique_data = []
        
        for item in data:
            item_key = item.get(key)
            if item_key and item_key not in seen:
                seen.add(item_key)
                unique_data.append(item)
        
        removed = len(data) - len(unique_data)
        if removed > 0:
            print(f"🔍 去重完成，移除 {removed} 条重复数据")
        
        return unique_data


# ====================================
# 命令行入口
# ====================================

def main():
    """命令行入口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='统一数据采集工具')
    parser.add_argument('platform', type=str, choices=['zhubajie', 'wuba', 'all'], help='采集平台')
    parser.add_argument('-o', '--output', type=str, default='./output/data.json', help='输出文件路径')
    parser.add_argument('--pages', type=int, default=10, help='采集页数')
    parser.add_argument('--category', type=str, default='all', help='分类（58同城）')
    
    args = parser.parse_args()
    
    all_data = []
    
    # 采集猪八戒
    if args.platform in ['zhubajie', 'all']:
        crawler = ZhuBaJieCrawler()
        data = crawler.crawl(start_page=1, max_pages=args.pages)
        all_data.extend(data)
    
    # 采集58同城
    if args.platform in ['wuba', 'all']:
        crawler = WuBaTongCrawler()
        data = crawler.crawl(start_page=1, max_pages=args.pages, category=args.category)
        all_data.extend(data)
    
    # 去重
    if all_data:
        all_data = DataSaver.deduplicate(all_data)
        
        # 保存
        DataSaver.save_json(all_data, args.output)
        print(f"✅ 采集完成！共 {len(all_data)} 条数据")
    else:
        print("⚠️ 未采集到数据")


if __name__ == '__main__':
    main()