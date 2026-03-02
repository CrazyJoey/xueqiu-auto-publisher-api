import os
import time
import markdown
import xueqiu
import yaml

# 读取配置
with open("config.yaml", "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

paragraph_length = config.get("paragraph_length", 250)
max_retries = config.get("max_retries", 3)

# 初始化雪球 Session
s = xueqiu.Session()
s.load_cookie_from_browser()  # 加载已登录 cookie

# 读取 Markdown 文件
articles_dir = "articles/"
articles = []
for filename in os.listdir(articles_dir):
    if filename.endswith(".md"):
        with open(os.path.join(articles_dir, filename), "r", encoding="utf-8") as f:
            lines = f.read().splitlines()
            title = lines[0]
            content = "\n".join(lines[1:])
            paragraphs = [content[i:i+paragraph_length] for i in range(0, len(content), paragraph_length)]
            articles.append({"title": title, "paragraphs": paragraphs})

# 发布文章函数
def publish_article(article):
    title = article["title"]
    content = "\n".join(article["paragraphs"])
    success = False
    retries = 0
    
    while not success and retries < max_retries:
        try:
            post = s.post_article(title=title, content=content)
            success = True
            print(f"发布成功: {title}")
            with open("data/logs/publish.log", "a", encoding="utf-8") as logf:
                logf.write(f"{title} 发布成功\n")
        except Exception as e:
            retries += 1
            print(f"发布失败，重试 {retries}: {e}")
            time.sleep(3)
            with open("data/logs/publish.log", "a", encoding="utf-8") as logf:
                logf.write(f"{title} 发布失败，重试 {retries}: {e}\n")

# 批量发布
for article in articles:
    publish_article(article)