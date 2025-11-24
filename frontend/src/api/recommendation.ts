import apiClient from './client'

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

// API函数
export async function getDailyRecommendation(): Promise<DailyRecommendation> {
  return apiClient.get('/recommendation/daily')
}

export async function refreshRecommendation(): Promise<DailyRecommendation> {
  return apiClient.post('/recommendation/refresh')
}
