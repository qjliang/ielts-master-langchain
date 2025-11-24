# IELTS Master LangChain

基于 **LangChain + RAG + DeepSeek** 的智能雅思学习系统

## 🌟 项目特色

### 核心功能
1. **智能问答** 💬
   - 基于RAG技术，检索本地文档和网络内容
   - 支持上下文理解
   - 专业的雅思学习建议

2. **智能翻译** 🌐
   - 英汉/汉英双向翻译
   - 支持上下文翻译
   - 专注于雅思专业术语

3. **每日推荐** 📚
   - 高质量IELTS对话（Band 7-8）
   - 学术文章（Band 8-9）
   - 每日学习小贴士

### 技术亮点
- **多模型支持**: DeepSeek(主)、GPT-4、Claude等
- **RAG检索**: 本地文档向量化 + 智能检索
- **异步架构**: FastAPI + 异步处理
- **现代前端**: Vue 3 + TypeScript + Tailwind CSS

---

## 📦 技术栈

### 后端
- **LangChain** 0.1+ - AI应用编排框架
- **FastAPI** - 现代化异步Web框架
- **DeepSeek API** - 主要LLM模型
- **ChromaDB** - 向量数据库
- **HuggingFace Embeddings** - 文本嵌入模型

### 前端
- **Vue 3.4** + **TypeScript 5**
- **Vite 5.0** - 极速构建工具
- **Tailwind CSS 3.4** - 原子化CSS
- **Element Plus** - Vue 3 UI组件库
- **Pinia** - 状态管理
- **Axios** - HTTP客户端

---

## 🚀 快速开始

### 前置要求
- Python 3.9+
- Node.js 18+
- DeepSeek API Key ([获取地址](https://platform.deepseek.com/))

### 后端安装

```bash
cd backend

# 1. 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置环境变量
cp .env.example .env
# 编辑 .env，填入你的 DEEPSEEK_API_KEY

# 4. 启动服务
python main.py
```

服务将在 `http://localhost:8000` 启动

API文档: `http://localhost:8000/api/docs`

### 前端安装

```bash
cd frontend

# 1. 安装依赖
npm install

# 2. 启动开发服务器
npm run dev
```

前端将在 `http://localhost:5173` 启动

---

## 📖 API文档

### 1. 智能问答

**POST** `/api/qa/ask`

```json
{
  "question": "雅思口语Part 2如何准备？",
  "use_rag": true,
  "model": "deepseek-chat"
}
```

**Response:**
```json
{
  "answer": "详细的回答内容...",
  "source_documents": [
    {
      "content": "相关文档片段",
      "metadata": {"source": "document.pdf"}
    }
  ],
  "model": "deepseek-chat",
  "rag_enabled": true
}
```

### 2. 智能翻译

**POST** `/api/translate`

```json
{
  "text": "Hello, how are you?",
  "source_lang": "auto",
  "context": "日常对话"
}
```

**Response:**
```json
{
  "translation": "你好，你好吗？",
  "source_language": "en",
  "target_language": "zh",
  "success": true
}
```

### 3. 每日推荐

**GET** `/api/recommendation/daily`

**Response:**
```json
{
  "date": "2025-11-19T10:00:00",
  "dialogue": {
    "topic": "job interview",
    "content": "对话内容...",
    "level": "Band 7-8"
  },
  "article": {
    "topic": "climate change",
    "content": "文章内容...",
    "level": "Band 8-9",
    "word_count": 280
  },
  "tip_of_the_day": "Practice speaking for 30 minutes daily..."
}
```

### 4. 文档上传

**POST** `/api/documents/upload`

上传PDF、DOCX、TXT文件到向量数据库

### 5. 文档检索

**POST** `/api/qa/search`

```json
{
  "query": "雅思写作技巧",
  "top_k": 5
}
```

---

## 🏗️ 项目结构

```
ielts-master-langchain/
├── backend/                      # Python后端
│   ├── app/
│   │   ├── api/                 # API路由
│   │   ├── core/                # 核心配置
│   │   ├── services/            # 业务服务
│   │   │   ├── model_manager.py       # 多模型管理
│   │   │   ├── rag_service.py         # RAG检索服务
│   │   │   ├── translation_service.py # 翻译服务
│   │   │   └── recommendation_service.py # 推荐服务
│   │   ├── models/              # 数据模型
│   │   └── utils/               # 工具函数
│   ├── data/
│   │   ├── chroma_db/          # 向量数据库
│   │   └── documents/          # 文档存储
│   ├── main.py                  # 应用入口
│   ├── requirements.txt         # Python依赖
│   └── .env.example            # 环境变量模板
│
├── frontend/                     # Vue3前端
│   ├── src/
│   │   ├── views/              # 页面组件
│   │   │   ├── Home.vue
│   │   │   ├── QA.vue
│   │   │   ├── Translation.vue
│   │   │   └── Daily.vue
│   │   ├── components/         # 通用组件
│   │   ├── stores/             # Pinia状态管理
│   │   ├── api/                # API调用
│   │   └── types/              # TypeScript类型
│   ├── package.json
│   ├── vite.config.ts
│   └── tailwind.config.js
│
├── docs/                        # 文档
└── README.md
```

---

## 🔑 环境变量配置

### 后端 (.env)

```bash
# DeepSeek API (必需)
DEEPSEEK_API_KEY=your-api-key-here
DEEPSEEK_API_BASE=https://api.deepseek.com/v1

# 备用模型 (可选)
OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-claude-key

# 服务配置
HOST=0.0.0.0
PORT=8000
DEBUG=True

# 模型选择
DEFAULT_MODEL=deepseek-chat
TRANSLATION_MODEL=deepseek-chat

# RAG配置
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
TOP_K_RESULTS=5
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

# 路径配置
DOCUMENTS_DIR=../data/documents
CHROMA_PERSIST_DIR=./data/chroma_db
```

---

## 🎯 使用指南

### 1. 添加文档到知识库

将你的IELTS学习资料（PDF、DOCX、TXT）放到 `data/documents/` 目录，系统会自动：
1. 加载文档
2. 分割成chunks
3. 向量化存储
4. 支持智能检索

### 2. 切换LLM模型

在 `.env` 中配置：
```bash
DEFAULT_MODEL=deepseek-chat  # deepseek-chat, gpt-4, gpt-3.5-turbo
```

或在API请求中指定：
```json
{
  "question": "...",
  "model": "gpt-4"
}
```

### 3. 调整检索参数

修改 `.env`：
```bash
CHUNK_SIZE=1000           # 文档分块大小
CHUNK_OVERLAP=200         # 重叠部分
TOP_K_RESULTS=5          # 返回相关文档数量
```

---

## 🎨 前端功能

### 主要页面

1. **首页** - 功能导航和快速入口
2. **智能问答** - RAG问答界面
3. **智能翻译** - 双语翻译工具
4. **每日推荐** - 查看每日内容

### UI组件

- 响应式设计 (Tailwind CSS)
- 暗黑模式支持
- 优雅的加载动画
- 实时Markdown渲染

---

## 📊 性能优化

### 后端
- ✅ 异步处理 (FastAPI + asyncio)
- ✅ 向量数据库缓存
- ✅ 每日推荐缓存(24小时)
- ✅ 连接池管理

### 前端
- ✅ 代码分割 (Vite)
- ✅ 懒加载路由
- ✅ API请求防抖
- ✅ 响应缓存

---

## 🔒 安全性

- API Key加密存储
- CORS跨域保护
- 请求速率限制
- 输入验证和清理

---

## 📝 开发计划

### 已完成 ✅
- [x] LangChain后端框架
- [x] 多模型管理器
- [x] RAG检索系统
- [x] 智能翻译服务
- [x] 每日推荐功能
- [x] API文档

### 待实现 🚧
- [x] Vue3前端界面
- [ ] 用户认证系统
- [ ] 学习进度追踪
- [ ] 语音识别集成
- [ ] 移动端适配

---

## 🛠️ 故障排除

### 1. DeepSeek API连接失败
**问题**: `Connection error`
**解决**:
- 检查API Key是否正确
- 确认网络连接
- 使用代理（如需要）

### 2. 向量数据库初始化失败
**问题**: `ChromaDB error`
**解决**:
- 删除 `data/chroma_db` 目录
- 重新启动服务

### 3. 文档加载失败
**问题**: `Document loading error`
**解决**:
- 确认文档格式（PDF、DOCX、TXT）
- 检查文件编码（UTF-8）
- 查看日志详细错误

---

## 📮 联系方式

- 项目地址: `/Users/qinjiliang/Desktop/100-其它/3-English/ielts-master-langchain/`
- 文档: `docs/` 目录
- API文档: http://localhost:8000/api/docs

---

## 📄 许可证

MIT License

---

**Happy Learning! 🎓**
