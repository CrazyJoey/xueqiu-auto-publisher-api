# 雪球自动发布系统 (API版本)

基于雪球API的完全自动化文章发布系统，无需浏览器GUI，支持远程服务器环境。

## 🚀 特性

- **完全API驱动**: 无需浏览器操作，纯API调用
- **远程友好**: 适合服务器环境，无需图形界面
- **批量发布**: 自动处理articles/目录中的多篇Markdown文章
- **智能分段**: 自动将长文本分割为200-250字的安全段落
- **自动重试**: 内置3次重试机制，确保发布成功率
- **定时发布**: 支持每天固定时间自动发布
- **日志记录**: 详细记录每篇文章的发布状态和重试信息

## 📁 目录结构

```
xueqiu-auto-publisher-api/
├── articles/              # Markdown文章目录
│   └── *.md              # 每篇文件第一行为标题，其余为正文
├── data/
│   └── logs/             # 发布日志目录
├── publisher_api.py      # 核心发布逻辑
├── scheduler_api.py      # 定时任务模块
├── config.yaml           # 配置文件
└── requirements.txt      # Python依赖列表
```

## ⚙️ 配置

**config.yaml**:
```yaml
paragraph_length: 250     # 每段字符长度
max_retries: 3           # 发布失败最大重试次数
publish_times:           # 定时发布时间
  - "09:00"
  - "20:00"
```

## 🚀 使用步骤

1. **准备环境**: 在本地Chrome中登录雪球账号一次
2. **安装依赖**: 
   ```bash
   pip install -r requirements.txt
   ```
3. **准备文章**: 将Markdown文章放入`articles/`目录
4. **运行发布**:
   ```bash
   # 批量发布所有文章
   python publisher_api.py
   
   # 启动定时发布
   python scheduler_api.py
   ```

## 📝 Markdown格式

每篇Markdown文件格式：
```markdown
文章标题
这里是正文内容...
可以包含多段文字...
```

## 🔧 技术要点

- **Cookie管理**: 使用browsercookie自动读取本地浏览器cookie
- **API稳定性**: 内置重试机制和错误处理
- **远程部署**: 完全无头模式，适合云服务器
- **扩展性**: 可轻松扩展为多账号、多IP批量发布

## 📊 日志管理

所有发布活动都会记录到`data/logs/publish.log`，包括：
- 成功发布记录
- 失败重试记录  
- 异常错误信息

## 🎯 适用场景

- 雪球投资博主自动化内容发布
- AI生成内容的批量发布
- 定时内容更新
- 远程服务器自动化部署