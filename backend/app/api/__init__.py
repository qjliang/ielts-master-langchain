"""
API Routes for IELTS Master LangChain
"""
from fastapi import APIRouter, UploadFile, File, HTTPException, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Optional, List
from loguru import logger

router = APIRouter()


# ============= 数据模型 =============

class QuestionRequest(BaseModel):
    """问答请求"""
    question: str
    use_rag: bool = True
    model: Optional[str] = None


class TranslationRequest(BaseModel):
    """翻译请求"""
    text: str
    source_lang: Optional[str] = None  # auto, en, zh
    target_lang: Optional[str] = None
    context: Optional[str] = None


class DocumentSearchRequest(BaseModel):
    """文档搜索请求"""
    query: str
    top_k: int = 5


# ============= 问答API =============

@router.post("/qa/ask")
async def ask_question(request: QuestionRequest, app_request: Request):
    """
    智能问答接口 - 使用RAG技术回答雅思相关问题
    """
    try:
        rag_service = app_request.app.state.rag_service
        result = await rag_service.query(
            question=request.question,
            use_rag=request.use_rag,
            model_name=request.model
        )
        return result
    except Exception as e:
        logger.error(f"❌ QA Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/qa/ask/stream")
async def ask_question_stream(request: QuestionRequest, app_request: Request):
    """
    智能问答接口（流式） - 使用RAG技术回答雅思相关问题
    """
    try:
        rag_service = app_request.app.state.rag_service
        return StreamingResponse(
            rag_service.query_stream(
                question=request.question,
                use_rag=request.use_rag,
                model_name=request.model
            ),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no"
            }
        )
    except Exception as e:
        logger.error(f"❌ QA Stream Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))



@router.post("/qa/search")
async def search_documents(request: DocumentSearchRequest, app_request: Request):
    """
    文档检索接口 - 搜索相关文档片段
    """
    try:
        rag_service = app_request.app.state.rag_service
        results = await rag_service.search_similar_documents(
            query=request.query,
            k=request.top_k
        )
        return {"results": results, "count": len(results)}
    except Exception as e:
        logger.error(f"❌ Search Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============= 翻译API =============

@router.post("/translate")
async def translate_text(request: TranslationRequest):
    """
    智能翻译接口 - 支持英汉互译
    """
    try:
        from app.services.translation_service import translation_service

        # 自动检测语言
        if not request.source_lang or request.source_lang == "auto":
            result = await translation_service.auto_translate(
                text=request.text,
                context=request.context
            )
        elif request.source_lang == "en":
            result = await translation_service.translate_en_to_zh(
                text=request.text,
                context=request.context
            )
        elif request.source_lang == "zh":
            result = await translation_service.translate_zh_to_en(
                text=request.text,
                context=request.context
            )
        else:
            raise HTTPException(status_code=400, detail="Unsupported language")

        return result
    except Exception as e:
        logger.error(f"❌ Translation Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/translate/stream")
async def translate_text_stream(request: TranslationRequest):
    """
    智能翻译接口（流式） - 支持英汉互译
    """
    try:
        from app.services.translation_service import translation_service

        # 确定翻译方向
        direction = "auto"
        if request.source_lang == "en":
            direction = "en_to_zh"
        elif request.source_lang == "zh":
            direction = "zh_to_en"

        return StreamingResponse(
            translation_service.translate_stream(
                text=request.text,
                direction=direction,
                context=request.context
            ),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no"
            }
        )
    except Exception as e:
        logger.error(f"❌ Translation Stream Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))



# ============= 每日推荐API =============

@router.get("/recommendation/daily")
async def get_daily_recommendation():
    """
    获取每日推荐 - 高质量IELTS内容
    """
    try:
        from app.services.recommendation_service import recommendation_service
        recommendation = await recommendation_service.get_daily_recommendation()
        return recommendation
    except Exception as e:
        logger.error(f"❌ Recommendation Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/recommendation/refresh")
async def refresh_recommendation():
    """
    刷新每日推荐
    """
    try:
        from app.services.recommendation_service import recommendation_service
        recommendation = await recommendation_service.generate_recommendation()
        return recommendation
    except Exception as e:
        logger.error(f"❌ Refresh Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/recommendation/refresh/stream")
async def refresh_recommendation_stream():
    """
    刷新每日推荐（流式）
    """
    try:
        from app.services.recommendation_service import recommendation_service
        return StreamingResponse(
            recommendation_service.generate_recommendation_stream(),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no"
            }
        )
    except Exception as e:
        logger.error(f"❌ Refresh Stream Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))



# ============= 文档管理API =============

@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...), app_request: Request = None):
    """
    上传文档到向量数据库
    """
    try:
        import os
        from app.core.config import settings

        # 保存上传的文件
        file_path = os.path.join(settings.UPLOAD_DIR, file.filename)
        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        # 添加到向量数据库
        rag_service = app_request.app.state.rag_service
        success = await rag_service.add_document(file_path)

        if success:
            return {
                "message": "Document uploaded successfully",
                "filename": file.filename,
                "success": True
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to process document")

    except Exception as e:
        logger.error(f"❌ Upload Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============= 模型管理API =============

@router.get("/models/list")
async def list_models():
    """
    列出所有可用模型
    """
    try:
        from app.services.model_manager import model_manager
        models = model_manager.list_available_models()
        return {"models": models, "default": "deepseek-chat"}
    except Exception as e:
        logger.error(f"❌ List Models Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
