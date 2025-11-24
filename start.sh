#!/bin/bash

# IELTS Master LangChain - 快速启动脚本 (macOS/Linux)

echo "🚀 IELTS Master LangChain - 启动助手"
echo "======================================"
echo ""

# 检查Python版本
echo "📝 检查环境..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 未找到 Python3，请先安装 Python 3.9+"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Python 版本: $PYTHON_VERSION"

# 检查Node.js版本
if ! command -v node &> /dev/null; then
    echo "❌ 未找到 Node.js，请先安装 Node.js 18+"
    exit 1
fi

NODE_VERSION=$(node -v)
echo "✅ Node.js 版本: $NODE_VERSION"

echo ""
echo "======================================"
echo "请选择要启动的服务:"
echo "1) 后端 (FastAPI)"
echo "2) 前端 (Vue3)"
echo "3) 全部启动"
echo "4) 初次安装 (安装所有依赖)"
echo "======================================"
read -p "请输入选项 (1-4): " choice

case $choice in
    1)
        echo ""
        echo "🔧 启动后端服务..."
        cd backend

        # 检查虚拟环境
        if [ ! -d "venv" ]; then
            echo "📦 创建虚拟环境..."
            python3 -m venv venv
        fi

        # 激活虚拟环境
        source venv/bin/activate

        # 检查依赖
        if [ ! -f "venv/bin/uvicorn" ]; then
            echo "📦 安装Python依赖..."
            pip install -r requirements.txt
        fi

        # 检查.env文件
        if [ ! -f ".env" ]; then
            echo "⚠️  未找到 .env 文件"
            echo "📋 正在从 .env.example 复制..."
            cp .env.example .env
            echo "❗请编辑 backend/.env 文件，填入你的 DEEPSEEK_API_KEY"
            echo "获取地址: https://platform.deepseek.com/"
            read -p "按Enter键继续..."
        fi

        echo "🚀 启动 FastAPI 服务 (http://localhost:8000)"
        python main.py
        ;;

    2)
        echo ""
        echo "🔧 启动前端服务..."
        cd frontend

        # 检查node_modules
        if [ ! -d "node_modules" ]; then
            echo "📦 安装前端依赖..."
            npm install
        fi

        echo "🚀 启动 Vue3 开发服务器 (http://localhost:5173)"
        npm run dev
        ;;

    3)
        echo ""
        echo "🔧 启动全部服务..."

        # 后端
        cd backend
        if [ ! -d "venv" ]; then
            python3 -m venv venv
        fi
        source venv/bin/activate
        if [ ! -f "venv/bin/uvicorn" ]; then
            pip install -r requirements.txt
        fi
        if [ ! -f ".env" ]; then
            cp .env.example .env
            echo "❗请编辑 backend/.env 文件，填入你的 API Keys"
        fi

        # 在后台启动后端
        echo "🚀 后端启动中..."
        python main.py &
        BACKEND_PID=$!
        cd ..

        # 等待后端启动
        sleep 3

        # 前端
        cd frontend
        if [ ! -d "node_modules" ]; then
            npm install
        fi

        echo "🚀 前端启动中..."
        npm run dev &
        FRONTEND_PID=$!

        echo ""
        echo "✅ 服务启动成功!"
        echo "📱 前端: http://localhost:5173"
        echo "🔌 后端: http://localhost:8000"
        echo "📚 API文档: http://localhost:8000/api/docs"
        echo ""
        echo "按 Ctrl+C 停止所有服务"

        # 等待用户中断
        trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
        wait
        ;;

    4)
        echo ""
        echo "📦 初次安装 - 安装所有依赖..."

        # 后端依赖
        echo "1️⃣ 安装后端依赖..."
        cd backend
        if [ ! -d "venv" ]; then
            python3 -m venv venv
        fi
        source venv/bin/activate
        pip install --upgrade pip
        pip install -r requirements.txt

        # 创建必要目录
        mkdir -p data/documents
        mkdir -p data/chroma_db
        mkdir -p logs

        # 复制.env
        if [ ! -f ".env" ]; then
            cp .env.example .env
            echo "✅ 已创建 .env 文件"
        fi
        cd ..

        # 前端依赖
        echo ""
        echo "2️⃣ 安装前端依赖..."
        cd frontend
        npm install
        cd ..

        echo ""
        echo "✅ 安装完成!"
        echo ""
        echo "⚠️  重要提示:"
        echo "1. 请编辑 backend/.env 文件"
        echo "2. 填入你的 DEEPSEEK_API_KEY"
        echo "3. 获取地址: https://platform.deepseek.com/"
        echo ""
        echo "然后运行: ./start.sh 选择选项3启动全部服务"
        ;;

    *)
        echo "❌ 无效选项"
        exit 1
        ;;
esac
