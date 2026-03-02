# 雪球 API 自动发布 Skill

## 目标
在雪球创作者后台通过 API 自动发布文章，完全远程可用，无需浏览器 GUI，支持批量 Markdown 文件、标题输入、正文分段、自动发布和重试机制。

## 技术特点
- **完全基于雪球 API**：无需浏览器操作，纯API驱动
- **远程环境友好**：适合服务器部署，无需GUI依赖  
- **自动分段处理**：每段200-250字，保证文章格式稳定
- **内置重试机制**：失败自动重试3次，提高发布成功率
- **批量发布支持**：自动处理articles/目录下所有Markdown文件
- **定时发布功能**：支持每天固定时间自动发布
- **完整日志记录**：记录每篇文章的发布状态和重试信息

## 依赖要求
- Python 3.7+
- 已在本地Chrome中登录雪球账号
- 安装依赖：`pip install xueqiu browsercookie markdown schedule pyyaml`

## 目录结构
```
xueqiu-auto-publisher-api/
├── articles/              # Markdown文章目录
│   └── *.md              # 每篇第一行为标题，其余为正文
├── data/
│   └── logs/             # 发布日志目录
├── publisher_api.py      # 核心发布逻辑
├── scheduler_api.py      # 定时任务模块  
├── config.yaml           # 配置文件
└── requirements.txt      # Python依赖列表
```

## 配置文件 (config.yaml)
```yaml
paragraph_length: 250     # 每段字符长度
max_retries: 3           # 发布失败最大重试次数  
publish_times:           # 定时发布时间
  - "09:00"
  - "20:00"
```

## 使用方法

### 批量发布
```bash
python publisher_api.py
```

### 定时发布
```bash
python scheduler_api.py
```

## 工作流程
1. **初始化Session**：使用xueqiu库和browsercookie加载已登录cookie
2. **读取Markdown**：解析articles/目录中的所有.md文件
3. **分段处理**：将正文按配置长度分割为多个段落
4. **API发布**：调用雪球API发布文章，带重试机制
5. **日志记录**：记录发布状态到data/logs/目录
6. **批量处理**：循环处理所有文章文件

## 扩展性
- **多账号支持**：可扩展为多账号批量发布
- **多IP环境**：适合分布式部署
- **自定义日志**：可按日期生成日志文件
- **文章生成**：可集成LLM自动生成文章内容

## 注意事项
- 确保本地Chrome已登录雪球账号
- 首次运行前请安装所有Python依赖
- 建议在稳定的网络环境下使用
- 单账号每日建议发布2-3篇文章，避免触发风控