# IELTS Master LangChain - 项目完整指南

## 📋 目录

1. [项目概述](#项目概述)
2. [技术架构](#技术架构)
3. [快速开始](#快速开始)
4. [详细功能](#详细功能)
5. [API文档](#api文档)
6. [开发指南](#开发指南)
7. [部署说明](#部署说明)
8. [常见问题](#常见问题)

---

## 项目概述

IELTS Master LangChain 是一个基于 LangChain + RAG (检索增强生成) 技术的智能雅思学习系统，提供三大核心功能：

- **智能问答**: 基于RAG技术的专业雅思学习问答
- **智能翻译**: 专注于雅思领域的英汉双向翻译
- **每日推荐**: 每天推送高质量的IELTS对话和学术文章

### 项目特点

✅ **多模型支持**: 优先使用 DeepSeek，支持 GPT-4、Claude 等多种大语言模型
✅ **RAG检索**: 智能检���本地文档和网络内容，提供更准确的回答
✅ **现代技术栈**: FastAPI + Vue3 + TypeScript + Tailwind CSS
✅ **完全异步**: 后端全异步处理，高性能响应
✅ **易于扩展**: 模块化设计，易于添加新功能

---

## 技术架构

### 后端架构

```
FastAPI Application
├── Model Manager (多模型管理)
│   ├── DeepSeek Chat
│   ├── GPT-4
│   └── GPT-3.5
├── RAG Service (检索增强生成)
│   ├── Document Loader (文档加载)
│   ├── Text Splitter (文本分割)
│   ├── Embeddings (向量化)
│   └── Vector Store (ChromaDB)
├── Translation Service (翻译)
│   ├── EN → ZH
│   └── ZH → EN
└── Recommendation Service (推荐)
    ├── Dialogue Generator
    └── Article Generator
```

### 前端架构

```
Vue 3 Application
├── Router (Vue Router 4)
│   ├── Home
│   ├── QA
│   ├── Translation
│   └── Daily
├── State Management (Pinia)
├── API Layer (Axios)
└── UI Components (Element Plus + Tailwind)
```

### 技术栈详情

| 层次 | 技术 | 版本 | 用途 |
|------|------|------|------|
| **后端框架** | FastAPI | Latest | 异步Web服务 |
| **AI框架** | LangChain | 0.1+ | AI应用编排 |
| **LLM模型** | DeepSeek | API | 主要语言模型 |
| **向量数据库** | ChromaDB | Latest | 文档向量存储 |
| **文本嵌入** | HuggingFace | all-MiniLM-L6-v2 | 文本向量化 |
| **前端框架** | Vue | 3.4 | 用户界面 |
| **构建工具** | Vite | 5.0 | 快速构建 |
| **UI组件** | Element Plus | 2.5 | Vue3组件库 |
| **CSS框架** | Tailwind CSS | 3.4 | 样式工具 |
| **类型系统** | TypeScript | 5.3 | 类型安全 |

---

## 快速开始

### 方式一: 使用启动脚本 (推荐)

#### macOS / Linux

```bash
# 赋予执行权限
chmod +x start.sh

# 运行启动脚本
./start.sh

# 选择选项 4 进行初次安装
# 然后选择选项 3 启动全部服务
```

#### Windows

```batch
# 双击运行
start.bat

# 选择选项 4 进行初次安装
# 然后选择选项 3 启动全部服务
```

### 方式二: 手动启动

#### 步骤1: 后端设置

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python3 -m venv venv

# 激活虚拟��境
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填入 DEEPSEEK_API_KEY

# 启动后端
python main.py
```

后端启动在: `http://localhost:8000`

#### 步骤2: 前端设置

```bash
# 新开一个终端
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端启动在: `http://localhost:5173`

### 步骤3: 配置 API Key

编辑 `backend/.env` 文件:

```env
DEEPSEEK_API_KEY=your-api-key-here
```

获取 API Key: https://platform.deepseek.com/

---

## 详细功能

### 1. 智能问答 (QA)

#### 功能特点

- ✅ 基于RAG技术的智能检索
- ✅ 多模型支持 (DeepSeek/GPT-4/GPT-3.5)
- ✅ 显示参考来源文档
- ✅ 历史记录管理
- ✅ 上下文理解

#### 使用方法

1. 访问 `/qa` 页面
2. 输入雅思学习相关问题
3. 选择是否启用 RAG 检索
4. 选择使用的模型
5. 提交问题，查看回答和来源

#### 技术实现

```python
# backend/app/services/rag_service.py
async def query(self, question: str, use_rag: bool = True):
    if use_rag:
        # 检索相关文档
        docs = self.vectorstore.similarity_search(question, k=5)

        # 构建上下文
        context = "\n\n".join([doc.page_content for doc in docs])

        # 使用LLM生成回答
        answer = await llm.ainvoke(prompt)

        return {
            "answer": answer,
            "source_documents": docs
        }
```

### 2. 智能翻译 (Translation)

#### 功能特点

- ✅ 英汉/汉英双向翻译
- ✅ 自动语言检测
- ✅ 支持上下文翻译
- ✅ 专注于雅思专业术语
- ✅ 常用短语快速输入

#### 使用方法

1. 访问 `/translation` 页面
2. 输入要翻译的文本
3. 选择源语言 (或自动检测)
4. 可选：添加上下文信息
5. 点击翻译，查看结果

#### 技术实现

```python
# backend/app/services/translation_service.py
async def translate(self, text: str, source_lang: str, context: str = ""):
    # 自动检测语言
    detected_lang = self._detect_language(text)

    # 选择翻译链
    if detected_lang == "en":
        result = await self.en_to_zh_chain.ainvoke({
            "text": text,
            "context": context
        })
    else:
        result = await self.zh_to_en_chain.ainvoke({
            "text": text,
            "context": context
        })

    return result
```

### 3. 每日推荐 (Daily Recommendations)

#### 功能特点

- ✅ 每日高质量 IELTS 对话 (Band 7-8)
- ✅ 每日学术文章 (Band 8-9)
- ✅ 每日学习小贴士
- ✅ 文本朗读功能 (TTS)
- ✅ 一键复制和刷新
- ✅ 24小时缓存

#### 使用方法

1. 访问 `/daily` 页面
2. 查看每日推荐的对话和文章
3. 点击"朗读"按钮听发音
4. 点击"复制"保存内容
5. 点击"刷新"获取新内容

#### 技术实现

```python
# backend/app/services/recommendation_service.py
async def generate_daily_recommendation(self):
    # 生成对话
    dialogue = await self._generate_dialogue(creative_llm)

    # 生成文章
    article = await self._generate_article(creative_llm)

    # 生成小贴士
    tip = await self._generate_tip(llm)

    # 缓存24小时
    cache.set("daily_recommendation", result, ttl=86400)

    return result
```

---

## API文档

### 基础信息

- **Base URL**: `http://localhost:8000/api`
- **Content-Type**: `application/json`
- **API文档**: `http://localhost:8000/api/docs`

### 端点列表

#### 1. 问答相关

##### POST /api/qa/ask

提交问题并获取回答

**Request Body**:
```json
{
  "question": "雅思口语Part 2如何准备？",
  "use_rag": true,
  "model": "deepseek-chat"
}
```

**Response**:
```json
{
  "answer": "准备雅思口语Part 2的建议...",
  "source_documents": [
    {
      "content": "相关文档内容",
      "metadata": {"source": "ielts_speaking_guide.pdf", "page": 15}
    }
  ],
  "model": "deepseek-chat",
  "rag_enabled": true
}
```

##### POST /api/qa/search

搜索相关文档

**Request Body**:
```json
{
  "query": "writing task 2 structure",
  "top_k": 5
}
```

**Response**:
```json
{
  "documents": [
    {
      "content": "文档内容片段",
      "metadata": {"source": "writing_guide.pdf"},
      "score": 0.92
    }
  ]
}
```

#### 2. 翻译相关

##### POST /api/translation/translate

翻译文本

**Request Body**:
```json
{
  "text": "Hello, how are you?",
  "source_lang": "auto",
  "context": "casual conversation"
}
```

**Response**:
```json
{
  "translation": "你好，你好吗？",
  "source_language": "en",
  "target_language": "zh",
  "success": true,
  "error": null
}
```

#### 3. 推荐相关

##### GET /api/recommendation/daily

获取每日推荐

**Response**:
```json
{
  "date": "2025-11-19T09:00:00",
  "dialogue": {
    "topic": "job interview",
    "content": "A: Good morning...",
    "level": "Band 7-8",
    "word_count": 180
  },
  "article": {
    "topic": "climate change",
    "content": "Climate change represents...",
    "level": "Band 8-9",
    "word_count": 280
  },
  "tip_of_the_day": "Practice speaking for 30 minutes daily to improve fluency."
}
```

##### POST /api/recommendation/refresh

刷新今日推荐

**Response**: 同上

#### 4. 模型管理

##### GET /api/models/list

获取可用模型列表

**Response**:
```json
{
  "models": ["deepseek-chat", "gpt-4", "gpt-3.5-turbo"],
  "default_model": "deepseek-chat"
}
```

#### 5. 文档管理

##### POST /api/documents/upload

上传文档到知识库

**Request**: `multipart/form-data`

**Response**:
```json
{
  "success": true,
  "filename": "ielts_guide.pdf",
  "chunks_created": 45,
  "message": "Document uploaded and indexed successfully"
}
```

##### GET /api/documents/list

列出所有文档

**Response**:
```json
{
  "documents": [
    {
      "filename": "ielts_guide.pdf",
      "upload_date": "2025-11-19T10:00:00",
      "chunks": 45
    }
  ]
}
```

---

## 开发指南

### 添加新的 API 端点

#### 后端

1. 在 `backend/app/api/` 创建新路由文件
2. 定义路由和处理函数
3. 在 `backend/app/api/__init__.py` 中注册路由

```python
# backend/app/api/new_feature.py
from fastapi import APIRouter

router = APIRouter(prefix="/new", tags=["New Feature"])

@router.post("/endpoint")
async def new_endpoint():
    return {"message": "Success"}
```

#### 前端

1. 在 `frontend/src/api/` 创建API服务文件
2. 定义TypeScript类型
3. 实现API调用函数

```typescript
// frontend/src/api/newFeature.ts
export interface NewRequest {
  data: string
}

export async function callNewApi(req: NewRequest): Promise<any> {
  return apiClient.post('/new/endpoint', req)
}
```

### 添加新的LLM模型

编辑 `backend/app/services/model_manager.py`:

```python
def _initialize_models(self):
    # 添加新模型
    self._models["new-model-name"] = ChatOpenAI(
        model="new-model-name",
        openai_api_key=settings.NEW_MODEL_API_KEY,
        temperature=0.7
    )
```

在 `.env` 中添加配置:

```env
NEW_MODEL_API_KEY=your-api-key
```

### 添加新的文档源

编辑 `backend/app/services/rag_service.py`:

```python
async def load_documents(self):
    # 添加网页加载器
    from langchain.document_loaders import WebBaseLoader

    web_loader = WebBaseLoader([
        "https://example.com/ielts-tips-1",
        "https://example.com/ielts-tips-2"
    ])
    web_docs = web_loader.load()

    documents.extend(web_docs)
```

### 自定义前端主题

编辑 `frontend/tailwind.config.js`:

```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#f0f9ff',
          100: '#e0f2fe',
          // ... 自定义你的主题色
          900: '#0c4a6e'
        }
      }
    }
  }
}
```

---

## 部署说明

### Docker 部署 (推荐)

```dockerfile
# Dockerfile (后端)
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
CMD ["python", "main.py"]
```

```dockerfile
# Dockerfile (前端)
FROM node:18-alpine as builder

WORKDIR /app
COPY package*.json ./
RUN npm install

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
```

`docker-compose.yml`:

```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    env_file:
      - ./backend/.env
    volumes:
      - ./backend/data:/app/data

  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - backend
```

### 传统部署

#### 后端 (使用 Systemd)

```ini
# /etc/systemd/system/ielts-backend.service
[Unit]
Description=IELTS Master Backend
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/ielts-master-langchain/backend
Environment="PATH=/var/www/ielts-master-langchain/backend/venv/bin"
ExecStart=/var/www/ielts-master-langchain/backend/venv/bin/python main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

#### 前端 (使用 Nginx)

```nginx
server {
    listen 80;
    server_name your-domain.com;

    root /var/www/ielts-master-langchain/frontend/dist;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}
```

---

## 常见问题

### 1. 后端启动失败

**问题**: `ModuleNotFoundError: No module named 'langchain'`

**解决**:
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

### 2. ChromaDB 初始化错误

**问题**: `chromadb.errors.InvalidDimensionException`

**解决**:
```bash
# 删除现有数据库
rm -rf backend/data/chroma_db

# 重启服务
python backend/main.py
```

### 3. API Key 无效

**问题**: `401 Unauthorized: Invalid API key`

**解决**:
- 检查 `backend/.env` 中的 API Key 是否正确
- 确认 API Key 有足够的额度
- 访问 https://platform.deepseek.com/ 检查状态

### 4. 前端无法连接后端

**问题**: `Network Error` 或 `CORS error`

**解决**:
- 确认后端正在运行 (`http://localhost:8000`)
- 检查 `frontend/vite.config.ts` 中的代理配置
- 检查 `backend/.env` 中的 CORS_ORIGINS 设置

### 5. 文档加载失败

**问题**: `Failed to load documents`

**解决**:
- 确认文档格式 (PDF, DOCX, TXT)
- 检查文件编码是否为 UTF-8
- 查看后端日志: `backend/logs/app.log`

### 6. npm install 失败

**问题**: 网络超时或依赖下载失败

**解决**:
```bash
# 使用国内镜像
npm config set registry https://registry.npmmirror.com
npm install
```

### 7. Python 依赖安装慢

**问题**: pip install 速度很慢

**解决**:
```bash
# 使用清华镜像
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
```

---

## 性能优化建议

### 后端优化

1. **启用缓存**
   - 每日推荐缓存 24 小时
   - 文档检索结果缓存

2. **向量数据库优化**
   - 调整 chunk_size 和 chunk_overlap
   - 使用更高效的嵌入模型

3. **异步处理**
   - 所有I/O操作使用 async/await
   - 使用连接池管理数据库连接

### 前端优化

1. **代码分割**
   - 路由懒加载
   - 组件按需导入

2. **资源优化**
   - 图片懒加载
   - 使用 CDN 加载静态资源

3. **缓存策略**
   - API 响应缓存
   - 本地存储历史记录

---

## 贡献指南

欢迎贡献代码！

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

---

## 许可证

MIT License - 查看 LICENSE 文件了解详情

---

## 联系方式

- 项目路径: `/Users/qinjiliang/Desktop/100-其它/3-English/ielts-master-langchain/`
- API 文档: http://localhost:8000/api/docs
- 前端应用: http://localhost:5173

---

**Happy Learning! 🎓**
