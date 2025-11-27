import apiClient, { streamRequest } from './client'

// 类型定义
export interface DialogueContent {
  topic: string
  content: string
  level: string
}

export interface ArticleContent {
  topic: string
  content: string
  level: string
  word_count: number
}

export interface DailyRecommendation {
  date: string
  dialogue: DialogueContent
  article: ArticleContent
  tip_of_the_day: string
}

// 流式响应回调接口
export interface StreamCallbacks {
  onDialogueContent?: (content: string) => void
  onArticleContent?: (content: string) => void
  onTipContent?: (content: string) => void
  onMetadata?: (metadata: any) => void
  onSectionChange?: (section: string) => void
  onError?: (error: Error) => void
  onComplete?: () => void
}

// API函数
export async function getDailyRecommendation(): Promise<DailyRecommendation> {
  return apiClient.get('/recommendation/daily')
}

export async function refreshRecommendation(): Promise<DailyRecommendation> {
  return apiClient.post('/recommendation/refresh')
}

/**
 * 流式刷新推荐API
 */
export async function refreshRecommendationStream(
  callbacks: StreamCallbacks
): Promise<() => void> {
  return streamRequest('/recommendation/refresh/stream', {}, {
    onMessage: (msg) => {
      if (msg.type === 'start') {
        // 开始生成
      } else if (msg.type === 'metadata') {
        // 接收主题信息
        callbacks.onMetadata?.(msg)
      } else if (msg.type === 'section') {
        // 切换章节
        callbacks.onSectionChange?.(msg.section)
      } else if (msg.type === 'content') {
        // 接收内容片段
        if (msg.section === 'dialogue') {
          callbacks.onDialogueContent?.(msg.content)
        } else if (msg.section === 'article') {
          callbacks.onArticleContent?.(msg.content)
        } else if (msg.section === 'tip') {
          callbacks.onTipContent?.(msg.content)
        }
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
