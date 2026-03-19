# 教材学习 Profile 生成器

一个基于 Streamlit 的单用户 Demo 应用，上传教材 PDF 后自动生成学习 profile，展示每章的掌握程度、学习达成度和核心知识点。

## 功能特点

- 📚 **PDF 解析**: 自动识别教材章节结构
- 📊 **Profile 生成**: 分析每章的掌握程度和核心知识点
- 💾 **本地存储**: JSON 文件持久化存储
- 🎨 **简洁界面**: 基于 Streamlit 的直观 UI

## 技术栈

- **前端**: Streamlit
- **后端**: Python + LangChain
- **存储**: JSON 文件
- **解析**: PyPDF2
- **数据模型**: Pydantic

## 项目结构

```
fine-grained-profile-second/
├── frontend/
│   ├── app.py                 # Streamlit 入口
│   ├── pages.py               # 主页面逻辑
│   ├── components.py          # UI 组件
│   └── user_data/
│       └── data_store.json    # 数据存储
├── backend/
│   ├── models.py              # 数据模型
│   ├── pdf_parser.py          # PDF 解析
│   ├── llm.py                 # LLM 调用（当前为 Mock）
│   ├── profile_service.py     # 业务服务
│   └── storage.py             # 存储封装
├── requirements.txt
└── README.md
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行应用

```bash
streamlit run frontend/app.py
```

### 3. 使用应用

1. 在浏览器中打开 `http://localhost:8501`
2. 上传一本教材 PDF
3. 点击"生成 Profile"按钮
4. 查看生成的学习 profile

## 当前实现

### PDF 解析
- 使用 PyPDF2 读取 PDF 内容
- 基于正则表达式识别章节标题（支持"第X章"、"Chapter X"等格式）

### Profile 生成
- **当前**: 使用 Mock LLM 基于章节内容生成模拟数据
- **掌握程度**: 根据章节内容长度生成 40%-95% 的随机值
- **达成度**: 根据掌握程度分段（<60% 基础，60-80% 进阶，>80% 精通）
- **核心知识点**: 从章节内容中提取高频关键词

### LangChain 集成
- 使用 `ChatPromptTemplate` 管理 prompt 模板
- 预留真实 LLM 接入点（参见 `backend/llm.py` 中的注释）

## 未来扩展

### 接入真实 LLM

在 `backend/llm.py` 中替换 Mock 实现：

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0.7,
    api_key="your-api-key"
)
```

### 多 Agent 支持

在 `backend/` 目录下添加更多 agent 文件：
- `outline_agent.py`: 大纲生成
- `analysis_agent.py`: 深度分析
- `quiz_agent.py`: 习题生成

### LangGraph 工作流

将 `profile_service.py` 重构为 LangGraph 工作流：
```python
from langgraph.graph import StateGraph

workflow = StateGraph(ProfileState)
workflow.add_node("parse", parse_pdf)
workflow.add_node("analyze", analyze_chapters)
workflow.add_node("generate", generate_profile)
```

### RAG 检索能力

在 service 层添加向量存储：
```python
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings

vectorstore = Chroma.from_documents(docs, OpenAIEmbeddings())
```

### 数据库迁移

将 JSON 存储替换为数据库：
- SQLite（本地开发）
- PostgreSQL（生产环境）
- MongoDB（文档存储）

## 注意事项

- 当前为单用户 Demo，不涉及认证和权限
- Mock LLM 生成的数据仅供演示
- PDF 解析效果取决于教材格式
- 数据存储在本地文件系统

## 开发建议

1. **添加新功能**: 先在 `backend/` 实现业务逻辑，再在 `frontend/` 添加 UI
2. **测试解析**: 可以使用 `data/samples/` 目录下的示例 PDF
3. **调试 LLM**: 查看 `backend/llm.py` 中的 prompt 模板
4. **扩展数据模型**: 在 `backend/models.py` 中添加新字段

## License

MIT License
