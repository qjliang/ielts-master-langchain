#!/bin/bash

# IELTS Master LangChain 后端启动脚本

echo "==========================================================="
echo "IELTS Master LangChain - Backend Startup"
echo "==========================================================="
echo ""

# 检查当前目录
if [ ! -f "main.py" ]; then
    echo "❌ Error: Please run this script from the backend directory"
    exit 1
fi

# 激活虚拟环境
echo "📦 Activating virtual environment..."
source venv/bin/activate

# 检查.env文件
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found"
    echo "📝 Creating .env from .env.example..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Please edit .env and add your DEEPSEEK_API_KEY!"
    echo ""
    read -p "Press Enter to continue after editing .env..."
fi

# 检查依赖是否安装
echo "🔍 Checking dependencies..."
python -c "import fastapi" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "📥 Installing dependencies..."
    pip install -r requirements.txt
    echo "✅ Dependencies installed"
else
    echo "✅ Dependencies already installed"
fi

# 创建必要的目录
echo "📁 Creating directories..."
mkdir -p data/chroma_db
mkdir -p data/documents
mkdir -p uploads
mkdir -p logs
echo "✅ Directories created"

# 设置环境变量（消除 tokenizers 警告）
export TOKENIZERS_PARALLELISM=false

# 启动服务
echo ""
echo "==========================================================="
echo "🚀 Starting IELTS Master LangChain API Server..."
echo "==========================================================="
echo ""
echo "📍 API Server: http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/api/docs"
echo "🔍 Health Check: http://localhost:8000/health"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# 运行FastAPI
python main.py
