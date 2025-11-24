import apiClient from './client'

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

// API函数
export async function askQuestion(data: QuestionRequest): Promise<QuestionResponse> {
  return apiClient.post('/qa/ask', data)
}

export async function searchDocuments(data: SearchRequest): Promise<SearchResponse> {
  return apiClient.post('/qa/search', data)
}

export async function getModels(): Promise<{ models: string[]; default: string }> {
  return apiClient.get('/models/list')
}
