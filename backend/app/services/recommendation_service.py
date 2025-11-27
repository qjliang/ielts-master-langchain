"""
Daily Recommendation Service
每日推荐高质量IELTS内容
"""
import json
import random
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, AsyncIterator
from pathlib import Path

from langchain.prompts import ChatPromptTemplate
from loguru import logger

from app.services.model_manager import model_manager
from app.core.config import settings


class RecommendationService:
    """每日推荐服务"""

    def __init__(self):
        self.cache_file = Path("data/recommendation_cache.json")
        self.cache_file.parent.mkdir(parents=True, exist_ok=True)
        self.current_recommendation: Optional[Dict[str, Any]] = None
        self.last_update: Optional[datetime] = None

    async def get_daily_recommendation(self) -> Dict[str, Any]:
        """
        获取每日推荐内容

        Returns:
            包含对话和文章的推荐内容
        """
        # 检查缓存是否有效
        if self._is_cache_valid():
            logger.info("📦 Using cached recommendation")
            return self.current_recommendation

        # 生成新的推荐
        return await self.generate_recommendation()

    def _is_cache_valid(self) -> bool:
        """检查缓存是否有效"""
        if not self.current_recommendation or not self.last_update:
            # 尝试从文件��载
            if self.cache_file.exists():
                try:
                    with open(self.cache_file, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        self.current_recommendation = data.get('recommendation')
                        self.last_update = datetime.fromisoformat(data.get('timestamp'))
                except Exception as e:
                    logger.error(f"❌ Error loading cache: {e}")
                    return False

        if not self.current_recommendation or not self.last_update:
            return False

        # 检查时间是否过期
        cache_duration = timedelta(hours=settings.RECOMMENDATION_CACHE_HOURS)
        return datetime.now() - self.last_update < cache_duration

    async def generate_recommendation(self) -> Dict[str, Any]:
        """
        生成新的推荐内容
        """
        logger.info("🎯 Generating new daily recommendation...")

        try:
            # 使用创作模型生成内容
            llm = model_manager.get_creative_model()

            # 生成对话内容
            dialogue = await self._generate_dialogue(llm)

            # 生成文章内容
            article = await self._generate_article(llm)

            # 组合推荐
            recommendation = {
                "date": datetime.now().isoformat(),
                "dialogue": dialogue,
                "article": article,
                "tip_of_the_day": await self._generate_tip(llm)
            }

            # 更新缓存
            self.current_recommendation = recommendation
            self.last_update = datetime.now()
            self._save_cache()

            logger.info("✅ Daily recommendation generated")
            return recommendation

        except Exception as e:
            logger.error(f"❌ Error generating recommendation: {e}")
            return self._get_fallback_recommendation()

    async def _generate_dialogue(self, llm) -> Dict[str, Any]:
        """生成高质量对话"""
        topics = [
            "job interview", "travel planning", "academic discussion",
            "shopping experience", "health and fitness", "technology trends",
            "environmental issues", "cultural differences", "education system"
        ]

        topic = random.choice(topics)

        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an IELTS speaking expert. Generate a high-quality, natural English dialogue suitable for IELTS preparation.

Requirements:
1. The dialogue should be between 2-3 people
2. Use authentic, idiomatic English
3. Include common IELTS vocabulary and expressions
4. Length: about 150-200 words
5. Provide Chinese translation for each line"""),
            ("human", f"Generate an engaging dialogue about: {topic}")
        ])

        chain = prompt | llm
        result = await chain.ainvoke({})

        return {
            "topic": topic,
            "content": result.content if hasattr(result, 'content') else str(result),
            "level": "Band 7-8"
        }

    async def _generate_article(self, llm) -> Dict[str, Any]:
        """生成高质量文章"""
        topics = [
            "climate change solutions", "artificial intelligence impact",
            "online education benefits", "sustainable development",
            "mental health awareness", "cultural preservation",
            "space exploration", "renewable energy"
        ]

        topic = random.choice(topics)

        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an IELTS writing expert. Generate a high-quality academic article suitable for IELTS Reading preparation.

Requirements:
1. Clear structure with introduction, body, and conclusion
2. Use advanced vocabulary and complex sentences
3. Length: about 250-300 words
4. Include topic-specific terminology
5. Band 8-9 writing quality"""),
            ("human", f"Write an academic article about: {topic}")
        ])

        chain = prompt | llm
        result = await chain.ainvoke({})

        return {
            "topic": topic,
            "content": result.content if hasattr(result, 'content') else str(result),
            "level": "Band 8-9",
            "word_count": len(result.content.split()) if hasattr(result, 'content') else 0
        }

    async def _generate_tip(self, llm) -> str:
        """生成每日提示"""
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an IELTS expert. Provide one valuable, practical tip for IELTS preparation."),
            ("human", "Give me today's IELTS preparation tip (one sentence, in English).")
        ])

        chain = prompt | llm
        result = await chain.ainvoke({})

        return result.content if hasattr(result, 'content') else str(result)

    def _save_cache(self):
        """保存缓存到文件"""
        try:
            cache_data = {
                "timestamp": self.last_update.isoformat(),
                "recommendation": self.current_recommendation
            }
            with open(self.cache_file, 'w', encoding='utf-8') as f:
                json.dump(cache_data, f, ensure_ascii=False, indent=2)
            logger.info("💾 Recommendation cached")
        except Exception as e:
            logger.error(f"❌ Error saving cache: {e}")

    async def generate_recommendation_stream(self) -> AsyncIterator[str]:
        """
        流式生成新的推荐内容

        Yields:
            JSON格式的流式数据块
        """
        logger.info("🎯 Generating new daily recommendation (streaming)...")

        try:
            # 发送开始信号
            yield f"data: {json.dumps({'type': 'start', 'timestamp': datetime.now().isoformat()}, ensure_ascii=False)}\n\n"

            # 使用创作模型生成内容
            llm = model_manager.get_creative_model()

            # 选择主题
            dialogue_topics = [
                "job interview", "travel planning", "academic discussion",
                "shopping experience", "health and fitness", "technology trends",
                "environmental issues", "cultural differences", "education system"
            ]
            article_topics = [
                "climate change solutions", "artificial intelligence impact",
                "online education benefits", "sustainable development",
                "mental health awareness", "cultural preservation",
                "space exploration", "renewable energy"
            ]

            dialogue_topic = random.choice(dialogue_topics)
            article_topic = random.choice(article_topics)

            # 发送主题信息
            yield f"data: {json.dumps({'type': 'metadata', 'dialogue_topic': dialogue_topic, 'article_topic': article_topic}, ensure_ascii=False)}\n\n"

            # 流式生成对话
            yield f"data: {json.dumps({'type': 'section', 'section': 'dialogue'}, ensure_ascii=False)}\n\n"

            dialogue_prompt = ChatPromptTemplate.from_messages([
                ("system", """You are an IELTS speaking expert. Generate a high-quality, natural English dialogue suitable for IELTS preparation.

Requirements:
1. The dialogue should be between 2-3 people
2. Use authentic, idiomatic English
3. Include common IELTS vocabulary and expressions
4. Length: about 150-200 words
5. Provide Chinese translation for each line"""),
                ("human", f"Generate an engaging dialogue about: {dialogue_topic}")
            ])

            dialogue_chain = dialogue_prompt | llm
            dialogue_content = []

            async for chunk in dialogue_chain.astream({}):
                content = chunk.content if hasattr(chunk, 'content') else str(chunk)
                if content:
                    dialogue_content.append(content)
                    data = {
                        "type": "content",
                        "section": "dialogue",
                        "content": content
                    }
                    yield f"data: {json.dumps(data, ensure_ascii=False)}\n\n"

            # 流式生成文章
            yield f"data: {json.dumps({'type': 'section', 'section': 'article'}, ensure_ascii=False)}\n\n"

            article_prompt = ChatPromptTemplate.from_messages([
                ("system", """You are an IELTS writing expert. Generate a high-quality academic article suitable for IELTS Reading preparation.

Requirements:
1. Clear structure with introduction, body, and conclusion
2. Use advanced vocabulary and complex sentences
3. Length: about 250-300 words
4. Include topic-specific terminology
5. Band 8-9 writing quality"""),
                ("human", f"Write an academic article about: {article_topic}")
            ])

            article_chain = article_prompt | llm
            article_content = []

            async for chunk in article_chain.astream({}):
                content = chunk.content if hasattr(chunk, 'content') else str(chunk)
                if content:
                    article_content.append(content)
                    data = {
                        "type": "content",
                        "section": "article",
                        "content": content
                    }
                    yield f"data: {json.dumps(data, ensure_ascii=False)}\n\n"

            # 流式生成每日提示
            yield f"data: {json.dumps({'type': 'section', 'section': 'tip'}, ensure_ascii=False)}\n\n"

            tip_prompt = ChatPromptTemplate.from_messages([
                ("system", "You are an IELTS expert. Provide one valuable, practical tip for IELTS preparation."),
                ("human", "Give me today's IELTS preparation tip (one sentence, in English).")
            ])

            tip_chain = tip_prompt | llm
            tip_content = []

            async for chunk in tip_chain.astream({}):
                content = chunk.content if hasattr(chunk, 'content') else str(chunk)
                if content:
                    tip_content.append(content)
                    data = {
                        "type": "content",
                        "section": "tip",
                        "content": content
                    }
                    yield f"data: {json.dumps(data, ensure_ascii=False)}\n\n"

            # 保存到缓存
            recommendation = {
                "date": datetime.now().isoformat(),
                "dialogue": {
                    "topic": dialogue_topic,
                    "content": "".join(dialogue_content),
                    "level": "Band 7-8"
                },
                "article": {
                    "topic": article_topic,
                    "content": "".join(article_content),
                    "level": "Band 8-9"
                },
                "tip_of_the_day": "".join(tip_content)
            }

            self.current_recommendation = recommendation
            self.last_update = datetime.now()
            self._save_cache()

            # 发送完成信号
            yield f"data: {json.dumps({'type': 'done'}, ensure_ascii=False)}\n\n"

            logger.info("✅ Daily recommendation generated (streaming)")

        except Exception as e:
            logger.error(f"❌ Error generating streaming recommendation: {e}")
            error_data = {
                "type": "error",
                "error": str(e)
            }
            yield f"data: {json.dumps(error_data, ensure_ascii=False)}\n\n"

    def _get_fallback_recommendation(self) -> Dict[str, Any]:
        """获取备用推荐内容"""
        return {
            "date": datetime.now().isoformat(),
            "dialogue": {
                "topic": "general conversation",
                "content": "A: How are you today?\nB: I'm doing great, thanks! How about you?",
                "level": "Basic"
            },
            "article": {
                "topic": "sample article",
                "content": "This is a sample article for IELTS practice.",
                "level": "Basic"
            },
            "tip_of_the_day": "Practice English every day for best results!"
        }


# 全局推荐服务实例
recommendation_service = RecommendationService()
