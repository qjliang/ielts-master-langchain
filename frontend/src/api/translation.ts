import apiClient, { streamRequest } from './client'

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

// 流式响应回调接口
export interface StreamCallbacks {
  onContent?: (content: string) => void
  onMetadata?: (metadata: any) => void
  onError?: (error: Error) => void
  onComplete?: () => void
}

// API函数
export async function translate(data: TranslationRequest): Promise<TranslationResponse> {
  return apiClient.post('/translate', data)
}

/**
 * 流式翻译API
 */
export async function translateStream(
  data: TranslationRequest,
  callbacks: StreamCallbacks
): Promise<() => void> {
  return streamRequest('/translate/stream', data, {
    onMessage: (msg) => {
      if (msg.type === 'metadata') {
        // 接收元数据（源语言、目标语言等）
        callbacks.onMetadata?.(msg)
      } else if (msg.type === 'content') {
        // 接收翻译内容片段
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
