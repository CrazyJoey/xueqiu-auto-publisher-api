# 雪球 API 自动发布 Skill Workflow

## 目标
在雪球创作者后台通过 API 自动发布文章，完全远程可用，无需浏览器 GUI，支持批量 Markdown 文件、标题输入、正文分段、自动发布和重试机制。

---

## Step 0: 准备

1. **本地 Chrome 登录雪球账号一次**
   - 确保在本地 Chrome 浏览器中已经登录雪球账号
   - browsercookie 将自动读取已登录的 cookie

2. **安装 Python 依赖**:
   ```bash
   pip install xueqiu browsercookie markdown schedule pyyaml
   ```

3. **准备 Markdown 文章**:
   - 将 Markdown 文章放入 `articles/` 文件夹
   - 每个文件第一行为标题，其余为正文

4. **配置 config.yaml**:
   ```yaml
   paragraph_length: 250
   max_retries: 3
   publish_times:
     - "09:00"
     - "20:00"
   ```

---

## Step 1: 初始化 Session
- 使用 `xueqiu.Session()` 创建会话对象
- 调用 `s.load_cookie_from_browser()` 自动加载已登录的 cookie
- 验证登录状态，确保可以正常调用 API

---

## Step 2: 读取 Markdown 文章
- 遍历 `articles/` 目录中的所有 `.md` 文件
- 解析每篇文章：第一行为标题，剩余内容为正文
- 按配置的 `paragraph_length` 对正文进行分段处理
- 构建文章对象列表，包含标题和分段后的正文

---

## Step 3: 发布文章（带重试机制）
- 调用 `s.post_article(title=title, content=content)` 发布文章
- 如果发布失败，自动重试最多 `max_retries` 次
- 每次重试间隔 3 秒，避免触发频率限制
- 成功发布后记录成功日志，失败记录错误详情

---

## Step 4: 定时发布
- 使用 `schedule` 库设置定时任务
- 根据 `config.yaml` 中的 `publish_times` 配置发布时间
- 支持多个时间点，如 `09:00` 和 `20:00`
- 定时任务循环执行，持续监控发布时间

---

## Step 5: 日志记录
- 每篇文章的发布状态、重试次数、异常信息记录到 `data/logs/`
- 日志文件按日期生成，便于追踪和排查问题
- 可自定义 log 文件名格式，支持详细的调试信息

---

## Step 6: 批量发布
- `articles/` 文件夹中多篇 Markdown 文件会依次读取和发布
- 自动处理标题提取和正文分段
- 每篇文章独立处理，失败不影响其他文章
- 每篇文章失败自动重试 3 次，保证发布成功率

---

## 技术要点

### 完全基于雪球 API
- 无需浏览器操作，纯 API 调用
- 远程环境完全可用，适合服务器部署
- 避免浏览器自动化带来的不稳定因素

### 自动分段输入
- 按配置长度自动分割长文本
- 保证文章格式稳定，避免雪球编辑器截断
- 支持自定义分段长度，适应不同需求

### 内置失败重试机制
- 自动检测发布失败并重试
- 可配置重试次数和间隔时间
- 提高整体发布成功率，减少人工干预

### 可扩展性强
- 支持多账号管理（通过不同 cookie 配置）
- 可扩展为多 IP 批量发布
- 模块化设计，便于功能扩展和维护

### 运行方式
- **批量发布**: `python publisher_api.py`
- **定时发布**: `python scheduler_api.py`
- **手动触发**: 直接调用 `publish_article()` 函数

### 稳定性保障
- 异常处理完善，避免程序崩溃
- 日志记录详细，便于问题排查
- 重试机制可靠，确保发布成功
- 资源管理合理，避免内存泄漏