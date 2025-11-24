import apiClient from './client'

// 类型定义
export interface TranslationRequest {
  text: string
  source_lang?: string  // 'auto', 'en', 'zh'
  target_lang?: string
  context?: string
}

export interface TranslationResponse {
  translation: string
  source_language: string
  target_language: string
  original_text?: string
  success: boolean
  error?: string
}

// API函数
export async function translate(data: TranslationRequest): Promise<TranslationResponse> {
  return apiClient.post('/translate', data)
}
