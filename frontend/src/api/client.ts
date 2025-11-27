import axios from 'axios'
import { ElMessage } from 'element-plus'

const apiClient = axios.create({
  baseURL: '/api',
  timeout: 60000, // LLM响应可能较慢
  headers: {
    'Content-Type': 'application/json',
  }
})

// 请求拦截器
apiClient.interceptors.request.use(
  (config) => {
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 响应拦截器
apiClient.interceptors.response.use(
  (response) => {
    return response.data
  },
  (error) => {
    const message = error.response?.data?.detail || error.message || '请求失败'
    ElMessage.error(message)
    return Promise.reject(error)
  }
)

/**
 * 流式请求处理器
 * @param url API端点URL
 * @param data 请求数据
 * @param onMessage 接收消息的回调函数
 * @param onError 错误处理回调函数
 * @param onComplete 完成回调函数
 * @returns 取消请求的函数
 */
export async function streamRequest(
  url: string,
  data: any,
  callbacks: {
    onMessage?: (data: any) => void
    onError?: (error: Error) => void
    onComplete?: () => void
  }
): Promise<() => void> {
  const { onMessage, onError, onComplete } = callbacks

  // 创建AbortController用于取消请求
  const abortController = new AbortController()

  try {
    const response = await fetch(`/api${url}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(data),
      signal: abortController.signal,
    })

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`)
    }

    const reader = response.body?.getReader()
    const decoder = new TextDecoder()

    if (!reader) {
      throw new Error('Response body is not readable')
    }

    // 读取流式数据
    const readStream = async () => {
      try {
        while (true) {
          const { done, value } = await reader.read()

          if (done) {
            onComplete?.()
            break
          }

          // 解码数据
          const chunk = decoder.decode(value, { stream: true })

          // 处理SSE格式的数据 (data: {...}\n\n)
          const lines = chunk.split('\n\n')

          for (const line of lines) {
            if (line.trim().startsWith('data: ')) {
              try {
                const jsonStr = line.trim().substring(6) // 移除 "data: "
                const data = JSON.parse(jsonStr)
                onMessage?.(data)
              } catch (e) {
                console.warn('Failed to parse SSE message:', line, e)
              }
            }
          }
        }
      } catch (error: any) {
        if (error.name !== 'AbortError') {
          console.error('Stream reading error:', error)
          onError?.(error)
        }
      }
    }

    // 开始读取流
    readStream()

  } catch (error: any) {
    if (error.name !== 'AbortError') {
      console.error('Stream request error:', error)
      ElMessage.error(error.message || '流式请求失败')
      onError?.(error)
    }
  }

  // 返回取消函数
  return () => {
    abortController.abort()
  }
}

export default apiClient
