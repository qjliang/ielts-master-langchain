import apiClient, { streamRequest } from './client'

// 类型定义
export interface QuestionRequest {
  question: string
  use_rag?: boolean
  model?: string
}

export interface SourceDocument {
  content: string
  metadata: Record<string, any>
}

export interface QuestionResponse {
  answer: string
  source_documents: SourceDocument[]
  model: string
  rag_enabled: boolean
}

export interface SearchRequest {
  query: string
  top_k?: number
}

export interface SearchResponse {
  results: SourceDocument[]
  count: number
}

// 流式响应回调接口
export interface StreamCallbacks {
  onContent?: (content: string) => void
  onMetadata?: (metadata: any) => void
  onError?: (error: Error) => void
  onComplete?: () => void
}

// API函数
export async function askQuestion(data: QuestionRequest): Promise<QuestionResponse> {
  return apiClient.post('/qa/ask', data)
}

/**
 * 流式问答API
 */
export async function askQuestionStream(
  data: QuestionRequest,
  callbacks: StreamCallbacks
): Promise<() => void> {
  let fullAnswer = ''
  let metadata: any = {}

  return streamRequest('/qa/ask/stream', data, {
    onMessage: (msg) => {
      if (msg.type === 'metadata') {
        // 接收元数据（来源文档、模型等）
        metadata = msg
        callbacks.onMetadata?.(msg)
      } else if (msg.type === 'content') {
        // 接收内容片段
        fullAnswer += msg.content
        callbacks.onContent?.(msg.content)
      } else if (msg.type === 'done') {
        // 完成
        callbacks.onComplete?.()
      } else if (msg.type === 'error') {
        // 错误
        callbacks.onError?.(new Error(msg.error))
      }
    },
    onError: callbacks.onError,
    onComplete: callbacks.onComplete,
  })
}

export async function searchDocuments(data: SearchRequest): Promise<SearchResponse> {
  return apiClient.post('/qa/search', data)
}

export async function getModels(): Promise<{ models: string[]; default: string }> {
  return apiClient.get('/models/list')
}
