@echo off
chcp 65001 > nul
title IELTS Master LangChain - 启动助手

echo.
echo ================================================
echo     IELTS Master LangChain - 启动助手
echo ================================================
echo.

:menu
echo 请选择要启动的服务:
echo.
echo [1] 后端 (FastAPI)
echo [2] 前端 (Vue3)
echo [3] 全部启动
echo [4] 初次安装 (安装所有依赖)
echo [5] 退出
echo.
set /p choice="请输入选项 (1-5): "

if "%choice%"=="1" goto backend
if "%choice%"=="2" goto frontend
if "%choice%"=="3" goto all
if "%choice%"=="4" goto install
if "%choice%"=="5" goto end
echo 无效选项，请重新选择
goto menu

:backend
echo.
echo ================================================
echo 启动后端服务...
echo ================================================
cd backend

if not exist venv (
    echo 创建虚拟环境...
    python -m venv venv
)

call venv\Scripts\activate

if not exist venv\Scripts\uvicorn.exe (
    echo 安装Python依赖...
    pip install -r requirements.txt
)

if not exist .env (
    echo 未找到 .env 文件，从 .env.example 复制...
    copy .env.example .env
    echo.
    echo ⚠️  重要: 请编辑 backend\.env 文件
    echo    填入你的 DEEPSEEK_API_KEY
    echo    获取地址: https://platform.deepseek.com/
    echo.
    pause
)

echo 启动 FastAPI 服务 (http://localhost:8000)
python main.py
goto end

:frontend
echo.
echo ================================================
echo 启动前端服务...
echo ================================================
cd frontend

if not exist node_modules (
    echo 安装前端依赖...
    npm install
)

echo 启动 Vue3 开发服务器 (http://localhost:5173)
npm run dev
goto end

:all
echo.
echo ================================================
echo 启动全部服务...
echo ================================================

REM 启动后端
cd backend
if not exist venv (
    python -m venv venv
)
call venv\Scripts\activate
if not exist venv\Scripts\uvicorn.exe (
    pip install -r requirements.txt
)
if not exist .env (
    copy .env.example .env
    echo ⚠️  请编辑 backend\.env 文件，填入你的 API Keys
)

start "IELTS-Backend" cmd /k "python main.py"
cd ..

REM 等待后端启动
timeout /t 5 /nobreak > nul

REM 启动前端
cd frontend
if not exist node_modules (
    npm install
)

start "IELTS-Frontend" cmd /k "npm run dev"
cd ..

echo.
echo ✅ 服务启动成功!
echo.
echo 📱 前端: http://localhost:5173
echo 🔌 后端: http://localhost:8000
echo 📚 API文档: http://localhost:8000/api/docs
echo.
echo 关闭窗口即可停止服务
pause
goto end

:install
echo.
echo ================================================
echo 初次安�� - 安装所有依赖
echo ================================================

REM 检查Python
python --version > nul 2>&1
if errorlevel 1 (
    echo ❌ 未找到 Python，请先安装 Python 3.9+
    pause
    goto menu
)
echo ✅ Python 已安装

REM 检查Node.js
node --version > nul 2>&1
if errorlevel 1 (
    echo ❌ 未找到 Node.js，请先安装 Node.js 18+
    pause
    goto menu
)
echo ✅ Node.js 已安装

echo.
echo 1️⃣ 安装后端依赖...
cd backend

if not exist venv (
    python -m venv venv
)
call venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt

REM 创建必要目录
if not exist data\documents mkdir data\documents
if not exist data\chroma_db mkdir data\chroma_db
if not exist logs mkdir logs

REM 复制.env
if not exist .env (
    copy .env.example .env
    echo ✅ 已创建 .env 文件
)
cd ..

echo.
echo 2️⃣ 安装前端依赖...
cd frontend
call npm install
cd ..

echo.
echo ================================================
echo ✅ 安装完成!
echo ================================================
echo.
echo ⚠️  重要提示:
echo 1. 请编辑 backend\.env 文件
echo 2. 填入你的 DEEPSEEK_API_KEY
echo 3. 获取地址: https://platform.deepseek.com/
echo.
echo 然后运行此脚本选择选项 [3] 启动全部服务
echo.
pause
goto menu

:end
echo.
echo 谢谢使用！
timeout /t 2 > nul
exit
