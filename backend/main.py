"""
IELTS Master LangChain - Main Application
基于LangChain的智能雅思学习系统
"""
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
from loguru import logger

# 设置环境变量（消除 tokenizers 警告）
os.environ["TOKENIZERS_PARALLELISM"] = "false"

from app.core.config import settings
from app.api import router as api_router
from app.services.rag_service import RAGService


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时初始��
    logger.info("🚀 Starting IELTS Master LangChain...")
    logger.info(f"📌 Environment: {'Development' if settings.DEBUG else 'Production'}")
    logger.info(f"🤖 Default Model: {settings.DEFAULT_MODEL}")

    # 初始化RAG服务
    rag_service = RAGService()
    await rag_service.initialize()
    app.state.rag_service = rag_service
    logger.info("✅ RAG Service initialized")

    yield

    # 关闭时清理
    logger.info("👋 Shutting down IELTS Master LangChain...")


# 创建FastAPI应用
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="基于LangChain和RAG技术的智能雅思学习系统",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    # lifespan参数用于管理应用的生命周期事件
    # 在应用启动时执行初始化操作(如初始化RAG服务)
    # 在应用关闭时执行清理操作
    # 这是FastAPI推荐的替代startup和shutdown事件的现代方式
    lifespan=lifespan
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# 注册API路由
app.include_router(api_router, prefix="/api")


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "Welcome to IELTS Master LangChain API",
        "version": settings.APP_VERSION,
        "docs": "/api/docs"
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "model": settings.DEFAULT_MODEL,
        "rag_enabled": True
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )
