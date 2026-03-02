#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
雪球自动发布脚本 - 简化版
直接使用requests调用雪球API，避免复杂的依赖
"""

import os
import time
import json
import yaml
import requests
from pathlib import Path

# 读取配置
with open("config.yaml", "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

paragraph_length = config.get("paragraph_length", 250)
max_retries = config.get("max_retries", 3)

# 雪球API配置
XUEQIU_API_URL = "https://xueqiu.com/statuses/create.json"
XUEQIU_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36",
    "Content-Type": "application/x-www-form-urlencoded",
    "Referer": "https://xueqiu.com/",
    "Origin": "https://xueqiu.com"
}

def load_cookies_from_browser():
    """从浏览器加载cookies"""
    try:
        import browsercookie
        # 尝试从Chrome加载cookies
        cookies = browsercookie.chrome()
        cookie_dict = {}
        for cookie in cookies:
            if cookie.domain.endswith('xueqiu.com'):
                cookie_dict[cookie.name] = cookie.value
        return cookie_dict
    except Exception as e:
        print(f"无法从浏览器加载cookies: {e}")
        print("请手动提供cookies或确保已登录雪球")
        return None

def publish_article_simple(title, content, cookies):
    """使用简单API发布文章"""
    print(f"开始发布文章: {title}")
    
    # 准备表单数据
    data = {
        'title': title,
        'text': content,
        'category': 'original',  # 原创文章
        'stock_symbol': '',      # 可选股票代码
        'tags': 'AI投资,国产替代,科技股,大模型,云计算'  # 标签
    }
    
    success = False
    retries = 0
    
    while not success and retries < max_retries:
        try:
            # 发送POST请求
            response = requests.post(
                XUEQIU_API_URL,
                data=data,
                headers=XUEQIU_HEADERS,
                cookies=cookies,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get('error_code', 0) == 0:
                    print(f"✅ 发布成功: {title}")
                    with open("data/logs/publish.log", "a", encoding="utf-8") as logf:
                        logf.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {title} 发布成功\n")
                    success = True
                else:
                    error_msg = result.get('error_description', '未知错误')
                    raise Exception(f"API返回错误: {error_msg}")
            else:
                raise Exception(f"HTTP {response.status_code}: {response.text}")
                
        except Exception as e:
            retries += 1
            print(f"❌ 发布失败，重试 {retries}: {e}")
            with open("data/logs/publish.log", "a", encoding="utf-8") as logf:
                logf.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {title} 发布失败，重试 {retries}: {e}\n")
            if retries < max_retries:
                time.sleep(3)
    
    return success

def read_markdown_article(file_path):
    """读取Markdown文章"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read().strip()
    
    lines = content.split('\n', 1)
    if len(lines) == 1:
        title = lines[0].strip('# ').strip()
        body = ""
    else:
        title = lines[0].strip('# ').strip()
        body = lines[1].strip()
    
    return title, body

def split_paragraphs(text, max_len=250):
    """将文本分割为安全长度的段落"""
    if not text.strip():
        return [""]
    
    paragraphs = text.split('\n')
    result = []
    for p in paragraphs:
        p = p.strip()
        if not p:
            continue
        if len(p) <= max_len:
            result.append(p)
        else:
            # 如果段落过长，按字符分割
            for i in range(0, len(p), max_len):
                result.append(p[i:i+max_len])
    return result

def main():
    """主函数"""
    print("🚀 雪球API自动发布系统启动")
    print("=" * 50)
    
    # 创建日志目录
    log_dir = Path("data/logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    
    # 加载cookies
    cookies = load_cookies_from_browser()
    if not cookies:
        print("❌ 无法加载cookies，请确保已在浏览器中登录雪球")
        return
    
    # 读取文章
    articles_dir = Path("articles")
    if not articles_dir.exists():
        print("❌ articles目录不存在")
        return
    
    article_files = list(articles_dir.glob("*.md"))
    if not article_files:
        print("❌ 没有找到待发布的文章")
        return
    
    print(f"找到 {len(article_files)} 篇文章待发布")
    
    # 发布文章
    for article_file in sorted(article_files):
        print(f"\n处理文章: {article_file.name}")
        
        try:
            title, content = read_markdown_article(article_file)
            if not title.strip():
                print("❌ 文章标题为空，跳过")
                continue
            
            # 分段处理（虽然API接受完整内容，但保持兼容性）
            paragraphs = split_paragraphs(content, paragraph_length)
            full_content = "\n".join(paragraphs)
            
            if publish_article_simple(title, full_content, cookies):
                # 移动到published目录
                published_dir = articles_dir / "published"
                published_dir.mkdir(exist_ok=True)
                article_file.rename(published_dir / article_file.name)
                print(f"✅ 文章发布成功: {article_file.name}")
            else:
                # 移动到failed目录
                failed_dir = articles_dir / "failed"
                failed_dir.mkdir(exist_ok=True)
                article_file.rename(failed_dir / article_file.name)
                print(f"❌ 文章发布失败: {article_file.name}")
            
            # 每篇文章之间等待
            time.sleep(5)
            
        except Exception as e:
            print(f"❌ 处理文章时出错 {article_file}: {e}")
            failed_dir = articles_dir / "failed"
            failed_dir.mkdir(exist_ok=True)
            article_file.rename(failed_dir / article_file.name)
    
    print("\n🎉 发布任务完成!")

if __name__ == "__main__":
    main()