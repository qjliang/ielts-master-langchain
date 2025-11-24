# IELTS Master LangChain - 快速启动指南

## Windows 用户启动脚本

本文件用于 Windows 环境快速启动项目。

### 使用方法

1. 双击运行 `start.bat`
2. 根据提示选择要启动的服务

### 手动启动

#### 后端启动

```batch
cd backend

REM 创建虚拟环境（首次运行）
python -m venv venv

REM 激活虚拟环境
venv\Scripts\activate

REM 安装依赖（首次运行）
pip install -r requirements.txt

REM 配置环境变量（首次运行）
copy .env.example .env
REM 编辑 .env 文件，填入你的 DEEPSEEK_API_KEY

REM 启动服务
python main.py
```

#### 前端启动

```batch
cd frontend

REM 安装依赖（首次运行）
npm install

REM 启动开发服务器
npm run dev
```

### 环境要求

- Python 3.9+
- Node.js 18+
- Git (可选)

### 获取 DeepSeek API Key

1. 访问 https://platform.deepseek.com/
2. 注册/登录账号
3. 创建 API Key
4. 复制到 `backend/.env` 文件中

### 访问地址

- 前端: http://localhost:5173
- 后端: http://localhost:8000
- API文档: http://localhost:8000/api/docs

### 常见问题

#### 1. Python 命令不存在

确保已安装 Python 并添加到系统 PATH

#### 2. Node 命令不存在

确保已安装 Node.js 并添加到系统 PATH

#### 3. 端口被占用

修改配置文件中的端口号:
- 后端: `backend/.env` 中的 `PORT`
- 前端: `frontend/vite.config.ts` 中的 `server.port`

#### 4. 依赖安装失败

尝试使用国内镜像:

```batch
REM Python
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt

REM Node
npm config set registry https://registry.npmmirror.com
npm install
```
