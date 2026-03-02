import schedule
import time
from publisher_api import articles, publish_article
import yaml

# 读取定时发布时间
with open("config.yaml", "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

publish_times = config.get("publish_times", ["09:00", "20:00"])

def publish_all():
    for article in articles:
        publish_article(article)

# 设置定时任务
for t in publish_times:
    schedule.every().day.at(t).do(publish_all)

print("定时发布任务启动...")
while True:
    schedule.run_pending()
    time.sleep(30)