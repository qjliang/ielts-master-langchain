"""
Translation Service using LangChain
智能翻译服务 - 支持英汉互译
"""
import json
from typing import Optional, Dict, Any, AsyncIterator
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
from loguru import logger

from app.services.model_manager import model_manager


class TranslationService:
    """翻译服务"""

    def __init__(self):
        self.en_to_zh_chain = None
        self.zh_to_en_chain = None
        self._initialize_chains()

    def _initialize_chains(self):
        """初始化翻译链"""
        # 英译中提示模板
        en_to_zh_template = ChatPromptTemplate.from_messages([
            ("system", """你是一个专业的英译中翻译助手，专注于雅思(IELTS)相关内容的翻译。

翻译要求：
1. 准确传达原文意思，保持专业性
2. 使用地道的中文表达
3. 保留专业术语的英文原文（用括号标注）
4. 对于雅思考试相关的表达，提供准确的中文术语

请直接给���翻译结果，不要添加额外解释。"""),
            ("human", "请将以下英文翻译成中文：\n\n{text}")
        ])

        # 中译英提示模板
        zh_to_en_template = ChatPromptTemplate.from_messages([
            ("system", """You are a professional Chinese-to-English translator specializing in IELTS content.

Translation requirements:
1. Accurately convey the original meaning while maintaining professionalism
2. Use natural and idiomatic English expressions
3. Ensure the translation is suitable for IELTS academic context
4. Maintain proper grammar and vocabulary level

Provide only the translation without additional explanations."""),
            ("human", "Please translate the following Chinese text to English:\n\n{text}")
        ])

        # 获取翻译专用模型（较低温度以保证准确性）
        translation_llm = model_manager.get_translation_model()

        # 创建翻译链
        self.en_to_zh_chain = LLMChain(
            llm=translation_llm,
            prompt=en_to_zh_template,
            verbose=False
        )

        self.zh_to_en_chain = LLMChain(
            llm=translation_llm,
            prompt=zh_to_en_template,
            verbose=False
        )

        logger.info("✅ Translation chains initialized")

    async def translate_en_to_zh(
        self,
        text: str,
        context: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        英译中

        Args:
            text: 要翻译的英文文本
            context: 可选的上下文信息

        Returns:
            翻译结果字典
        """
        try:
            if not text or not text.strip():
                return {
                    "translation": "",
                    "source_language": "en",
                    "target_language": "zh",
                    "error": "Input text is empty"
                }

            # 如果提供了上下文，添加到文本中
            if context:
                full_text = f"Context: {context}\n\nText to translate: {text}"
            else:
                full_text = text

            # 执行翻译
            result = await self.en_to_zh_chain.ainvoke({"text": full_text})

            translation = result["text"] if isinstance(result, dict) else result

            return {
                "translation": translation.strip(),
                "source_language": "en",
                "target_language": "zh",
                "original_text": text,
                "success": True
            }

        except Exception as e:
            logger.error(f"❌ Translation error (EN->ZH): {e}")
            return {
                "translation": "",
                "source_language": "en",
                "target_language": "zh",
                "error": str(e),
                "success": False
            }

    async def translate_zh_to_en(
        self,
        text: str,
        context: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        中译英

        Args:
            text: 要翻译的中文文本
            context: 可选的上下文信息

        Returns:
            翻译结果字典
        """
        try:
            if not text or not text.strip():
                return {
                    "translation": "",
                    "source_language": "zh",
                    "target_language": "en",
                    "error": "Input text is empty"
                }

            # 如果提供了上下文，添加到文本中
            if context:
                full_text = f"Context: {context}\n\nText to translate: {text}"
            else:
                full_text = text

            # 执行翻译
            result = await self.zh_to_en_chain.ainvoke({"text": full_text})

            translation = result["text"] if isinstance(result, dict) else result

            return {
                "translation": translation.strip(),
                "source_language": "zh",
                "target_language": "en",
                "original_text": text,
                "success": True
            }

        except Exception as e:
            logger.error(f"❌ Translation error (ZH->EN): {e}")
            return {
                "translation": "",
                "source_language": "zh",
                "target_language": "en",
                "error": str(e),
                "success": False
            }

    async def auto_translate(
        self,
        text: str,
        context: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        自动检测语言并翻译

        Args:
            text: 要翻译的文本
            context: 可选的上下文信息

        Returns:
            翻译结果字典
        """
        # 简单的语言检测：如果包含中文字符则认为是��文
        is_chinese = any('\u4e00' <= char <= '\u9fff' for char in text)

        if is_chinese:
            return await self.translate_zh_to_en(text, context)
        else:
            return await self.translate_en_to_zh(text, context)

    async def translate_stream(
        self,
        text: str,
        direction: str = "auto",
        context: Optional[str] = None
    ) -> AsyncIterator[str]:
        """
        流式翻译

        Args:
            text: 要翻译的文本
            direction: 翻译方向 ("en_to_zh", "zh_to_en", "auto")
            context: 可选的上下文信息

        Yields:
            JSON格式的流式数据块
        """
        try:
            if not text or not text.strip():
                yield f"data: {json.dumps({'type': 'error', 'error': 'Input text is empty'}, ensure_ascii=False)}\n\n"
                return

            # 确定翻译方向
            if direction == "auto":
                is_chinese = any('\u4e00' <= char <= '\u9fff' for char in text)
                direction = "zh_to_en" if is_chinese else "en_to_zh"

            # 选择对应的模板
            if direction == "en_to_zh":
                template = ChatPromptTemplate.from_messages([
                    ("system", """你是一个专业的英译中翻译助手，专注于雅思(IELTS)相关内容的翻译。

翻译要求：
1. 准确传达原文意思，保持专业性
2. 使用地道的中文表达
3. 保留专业术语的英文原文（用括号标注）
4. 对于雅思考试相关的表达，提供准确的中文术语

请直接给出翻译结果，不要添加额外解释。"""),
                    ("human", "请将以下英文翻译成中文：\n\n{text}")
                ])
                source_lang = "en"
                target_lang = "zh"
            else:
                template = ChatPromptTemplate.from_messages([
                    ("system", """You are a professional Chinese-to-English translator specializing in IELTS content.

Translation requirements:
1. Accurately convey the original meaning while maintaining professionalism
2. Use natural and idiomatic English expressions
3. Ensure the translation is suitable for IELTS academic context
4. Maintain proper grammar and vocabulary level

Provide only the translation without additional explanations."""),
                    ("human", "Please translate the following Chinese text to English:\n\n{text}")
                ])
                source_lang = "zh"
                target_lang = "en"

            # 发送元数据
            metadata = {
                "type": "metadata",
                "source_language": source_lang,
                "target_language": target_lang,
                "original_text": text
            }
            yield f"data: {json.dumps(metadata, ensure_ascii=False)}\n\n"

            # 准备文本
            if context:
                full_text = f"Context: {context}\n\nText to translate: {text}"
            else:
                full_text = text

            # 获取模型并流式生成翻译
            llm = model_manager.get_translation_model()
            chain = template | llm

            async for chunk in chain.astream({"text": full_text}):
                content = chunk.content if hasattr(chunk, 'content') else str(chunk)
                if content:
                    data = {
                        "type": "content",
                        "content": content
                    }
                    yield f"data: {json.dumps(data, ensure_ascii=False)}\n\n"

            # 发送结束信号
            yield f"data: {json.dumps({'type': 'done'}, ensure_ascii=False)}\n\n"

        except Exception as e:
            logger.error(f"❌ Stream translation error: {e}")
            error_data = {
                "type": "error",
                "error": str(e)
            }
            yield f"data: {json.dumps(error_data, ensure_ascii=False)}\n\n"

# 全局翻译服务实例
translation_service = TranslationService()
