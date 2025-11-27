"""
RAG (Retrieval-Augmented Generation) Service
基于向量数据库的文档检索和问答系统
"""
import os
import json
from typing import List, Optional, Dict, Any, AsyncIterator
from pathlib import Path

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader,
    DirectoryLoader
)
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_core.prompts import ChatPromptTemplate
from loguru import logger

from app.core.config import settings
from app.services.model_manager import model_manager


class RAGService:
    """RAG检索增强生成服务"""

    def __init__(self):
        self.vectorstore: Optional[Chroma] = None
        self.embeddings = None
        self.text_splitter = None
        self.qa_chain = None

    async def initialize(self):
        """初始化RAG服务"""
        logger.info("🔧 Initializing RAG Service...")

        # 初始化嵌入模型
        self.embeddings = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL,
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )
        logger.info(f"✅ Embedding model loaded: {settings.EMBEDDING_MODEL}")

        # 初始化文本分割器
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.CHUNK_SIZE,
            chunk_overlap=settings.CHUNK_OVERLAP,
            separators=["\n\n", "\n", "。", "！", "？", ".", "!", "?", " ", ""]
        )

        # 加载或创建向量数据库
        await self._load_or_create_vectorstore()

        # 初始化QA链
        await self._initialize_qa_chain()

        logger.info("✅ RAG Service initialized successfully")

    async def _load_or_create_vectorstore(self):
        """加载或创建向量数据库"""
        persist_dir = settings.CHROMA_PERSIST_DIR

        # 确保目录存在
        os.makedirs(persist_dir, exist_ok=True)

        # 检查是否已存在向量数据库
        if os.path.exists(os.path.join(persist_dir, "chroma.sqlite3")):
            logger.info("📂 Loading existing vector database...")
            self.vectorstore = Chroma(
                persist_directory=persist_dir,
                embedding_function=self.embeddings
            )
            logger.info(f"✅ Loaded {self.vectorstore._collection.count()} documents from database")
        else:
            logger.info("🆕 Creating new vector database...")
            self.vectorstore = Chroma(
                persist_directory=persist_dir,
                embedding_function=self.embeddings
            )

            # 加载初始文档
            await self.load_documents_from_directory(settings.DOCUMENTS_DIR)

    async def _initialize_qa_chain(self):
        """初始化问答链"""
        # 自定义提示模板
        template = """你是一个专业的雅思(IELTS)学习助手。请基于以下上下文信息回答用户的问题。

如果你不知道答案，请诚实地说"我不确定"，不要编造答案。
请用专业、友好的语气回答，并尽可能提供实用的学习建议。

上下文信息：
{context}

问题: {question}

详细回答:"""

        QA_PROMPT = PromptTemplate(
            template=template,
            input_variables=["context", "question"]
        )

        # 创建QA链
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=model_manager.get_qa_model(),
            chain_type="stuff",
            retriever=self.vectorstore.as_retriever(
                search_kwargs={"k": settings.TOP_K_RESULTS}
            ),
            return_source_documents=True,
            chain_type_kwargs={"prompt": QA_PROMPT}
        )

    async def load_documents_from_directory(self, directory: str) -> int:
        """
        从目录加载文档到向量数据库

        Args:
            directory: 文档目录路径

        Returns:
            加载的文档数量
        """
        if not os.path.exists(directory):
            logger.warning(f"Directory not found: {directory}")
            return 0

        documents = []
        doc_count = 0

        # 支持的文件类型
        file_types = {
            "*.txt": TextLoader,
            "*.pdf": PyPDFLoader,
            "*.docx": Docx2txtLoader,
        }

        try:
            for pattern, loader_class in file_types.items():
                loader = DirectoryLoader(
                    directory,
                    glob=pattern,
                    loader_cls=loader_class,
                    show_progress=True
                )
                docs = loader.load()
                documents.extend(docs)
                doc_count += len(docs)

            if documents:
                # 分割文档
                split_docs = self.text_splitter.split_documents(documents)
                logger.info(f"📄 Split {len(documents)} documents into {len(split_docs)} chunks")

                # 添加到向量数据库
                self.vectorstore.add_documents(split_docs)
                logger.info(f"✅ Added {len(split_docs)} chunks to vector database")

                return len(split_docs)
            else:
                logger.warning("No documents found in directory")
                return 0

        except Exception as e:
            logger.error(f"❌ Error loading documents: {e}")
            return 0

    async def query(
        self,
        question: str,
        use_rag: bool = True,
        model_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        智能问答

        Args:
            question: 用户问题
            use_rag: 是否使用RAG检索
            model_name: 指定使用的模型

        Returns:
            包含答案和来源的字典
        """
        try:
            if use_rag and self.qa_chain:
                # 使用RAG问答
                result = await self.qa_chain.ainvoke({"query": question})

                return {
                    "answer": result["result"],
                    "source_documents": [
                        {
                            "content": doc.page_content,
                            "metadata": doc.metadata
                        }
                        for doc in result.get("source_documents", [])
                    ],
                    "model": settings.QA_MODEL,
                    "rag_enabled": True
                }
            else:
                # 直接使用LLM
                llm = model_manager.get_model(model_name)
                answer = await llm.ainvoke(question)

                return {
                    "answer": answer.content if hasattr(answer, 'content') else str(answer),
                    "source_documents": [],
                    "model": model_name or settings.DEFAULT_MODEL,
                    "rag_enabled": False
                }

        except Exception as e:
            logger.error(f"❌ Query error: {e}")
            return {
                "answer": f"抱歉，处理您的问题时出现错误：{str(e)}",
                "source_documents": [],
                "error": str(e)
            }

    async def query_stream(
        self,
        question: str,
        use_rag: bool = True,
        model_name: Optional[str] = None
    ) -> AsyncIterator[str]:
        """
        流式智能问答

        Args:
            question: 用户问题
            use_rag: 是否使用RAG检索
            model_name: 指定使用的模型

        Yields:
            JSON格式的流式数据块
        """
        try:
            if use_rag and self.qa_chain:
                # 先检索相关文档
                retriever = self.vectorstore.as_retriever(
                    search_kwargs={"k": settings.TOP_K_RESULTS}
                )
                docs = await retriever.ainvoke(question)

                # 发送元数据
                metadata = {
                    "type": "metadata",
                    "model": settings.QA_MODEL,
                    "rag_enabled": True,
                    "source_documents": [
                        {
                            "content": doc.page_content,
                            "metadata": doc.metadata
                        }
                        for doc in docs
                    ]
                }
                yield f"data: {json.dumps(metadata, ensure_ascii=False)}\n\n"

                # 构建上下文
                context = "\n\n".join([doc.page_content for doc in docs])

                # 创建提示
                template = """你是一个专业的雅思(IELTS)学习助手。请基于以下上下文信息回答用户的问题。

如果你不知道答案，请诚实地说"我不确定"，不要编造答案。
请用专业、友好的语气回答，并尽可能提供实用的学习建议。

上下文信息：
{context}

问题: {question}

详细回答:"""

                prompt = ChatPromptTemplate.from_template(template)
                llm = model_manager.get_qa_model()

                # 流式生成答案
                chain = prompt | llm
                async for chunk in chain.astream({"context": context, "question": question}):
                    content = chunk.content if hasattr(chunk, 'content') else str(chunk)
                    if content:
                        data = {
                            "type": "content",
                            "content": content
                        }
                        yield f"data: {json.dumps(data, ensure_ascii=False)}\n\n"

            else:
                # 直接使用LLM流式输出
                llm = model_manager.get_model(model_name)

                # 发送元数据
                metadata = {
                    "type": "metadata",
                    "model": model_name or settings.DEFAULT_MODEL,
                    "rag_enabled": False,
                    "source_documents": []
                }
                yield f"data: {json.dumps(metadata, ensure_ascii=False)}\n\n"

                # 流式生成答案
                async for chunk in llm.astream(question):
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
            logger.error(f"❌ Stream query error: {e}")
            error_data = {
                "type": "error",
                "error": str(e)
            }
            yield f"data: {json.dumps(error_data, ensure_ascii=False)}\n\n"


    async def add_document(self, file_path: str) -> bool:
        """添加单个文档到向量数据库"""
        try:
            # 根据文件类型选择加载器
            if file_path.endswith('.pdf'):
                loader = PyPDFLoader(file_path)
            elif file_path.endswith('.txt'):
                loader = TextLoader(file_path)
            elif file_path.endswith('.docx'):
                loader = Docx2txtLoader(file_path)
            else:
                logger.warning(f"Unsupported file type: {file_path}")
                return False

            # 加载和分割
            documents = loader.load()
            split_docs = self.text_splitter.split_documents(documents)

            # 添加到向量库
            self.vectorstore.add_documents(split_docs)

            logger.info(f"✅ Added document: {file_path} ({len(split_docs)} chunks)")
            return True

        except Exception as e:
            logger.error(f"❌ Error adding document: {e}")
            return False

    async def search_similar_documents(
        self,
        query: str,
        k: int = 5
    ) -> List[Dict[str, Any]]:
        """搜索相似文档"""
        try:
            docs = self.vectorstore.similarity_search(query, k=k)
            return [
                {
                    "content": doc.page_content,
                    "metadata": doc.metadata
                }
                for doc in docs
            ]
        except Exception as e:
            logger.error(f"❌ Search error: {e}")
            return []
