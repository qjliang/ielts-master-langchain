"""
Multi-Model Manager for LangChain
支持DeepSeek、OpenAI、Claude等多个模型
"""
from typing import Optional, Dict, Any
from langchain_openai import ChatOpenAI
from langchain_core.language_models.base import BaseLanguageModel
from loguru import logger

from app.core.config import settings


class ModelManager:
    """多模型管理器"""

    def __init__(self):
        self._models: Dict[str, BaseLanguageModel] = {}
        self._initialize_models()

    def _initialize_models(self):
        """初始化支持的模型"""
        # DeepSeek模型 (主要使用)
        if settings.DEEPSEEK_API_KEY:
            try:
                self._models["deepseek-chat"] = ChatOpenAI(
                    model="deepseek-chat",
                    openai_api_key=settings.DEEPSEEK_API_KEY,
                    openai_api_base=settings.DEEPSEEK_API_BASE,
                    temperature=settings.DEFAULT_TEMPERATURE,
                    max_tokens=4000
                )
                logger.info("✅ DeepSeek model initialized")
            except Exception as e:
                logger.error(f"❌ DeepSeek initialization failed: {e}")

        # OpenAI模型 (备用)
        if settings.OPENAI_API_KEY:
            try:
                self._models["gpt-4"] = ChatOpenAI(
                    model="gpt-4",
                    openai_api_key=settings.OPENAI_API_KEY,
                    temperature=settings.DEFAULT_TEMPERATURE
                )
                self._models["gpt-3.5-turbo"] = ChatOpenAI(
                    model="gpt-3.5-turbo",
                    openai_api_key=settings.OPENAI_API_KEY,
                    temperature=settings.DEFAULT_TEMPERATURE
                )
                logger.info("✅ OpenAI models initialized")
            except Exception as e:
                logger.error(f"❌ OpenAI initialization failed: {e}")

    def get_model(
        self,
        model_name: Optional[str] = None,
        temperature: Optional[float] = None
    ) -> BaseLanguageModel:
        """
        获取指定模型

        Args:
            model_name: 模型名称，默认使用配置的默认模型
            temperature: 温度参数，控制输出随机性

        Returns:
            LangChain模型实例
        """
        if model_name is None:
            model_name = settings.DEFAULT_MODEL

        if model_name not in self._models:
            logger.warning(f"Model {model_name} not found, using default")
            model_name = settings.DEFAULT_MODEL

        model = self._models.get(model_name)

        if model is None:
            raise ValueError(f"No models available. Please configure API keys.")

        # 如果指定了温度参数，创建新实例
        if temperature is not None and hasattr(model, 'temperature'):
            # 创建模型的副本并设置温度
            if isinstance(model, ChatOpenAI):
                return ChatOpenAI(
                    model=model.model_name,
                    openai_api_key=model.openai_api_key,
                    openai_api_base=getattr(model, 'openai_api_base', None),
                    temperature=temperature
                )

        return model

    def get_translation_model(self) -> BaseLanguageModel:
        """获取翻译专用模型（较低温度）"""
        return self.get_model(
            model_name=settings.TRANSLATION_MODEL,
            temperature=settings.TRANSLATION_TEMPERATURE
        )

    def get_qa_model(self) -> BaseLanguageModel:
        """获取问答专用模型"""
        return self.get_model(
            model_name=settings.QA_MODEL,
            temperature=settings.DEFAULT_TEMPERATURE
        )

    def get_creative_model(self) -> BaseLanguageModel:
        """获取创作专用模型（较高温度）"""
        return self.get_model(
            model_name=settings.DEFAULT_MODEL,
            temperature=settings.CREATIVE_TEMPERATURE
        )

    def list_available_models(self) -> list:
        """列出所有可用模型"""
        return list(self._models.keys())

    def is_model_available(self, model_name: str) -> bool:
        """检查模型是否可用"""
        return model_name in self._models


# 全局模型管理器实例
model_manager = ModelManager()
