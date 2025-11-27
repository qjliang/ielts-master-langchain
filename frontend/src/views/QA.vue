<template>
  <div class="max-w-4xl mx-auto space-y-6 animate-fade-in">
    <!-- Header -->
    <div class="text-center mb-8">
      <h1 class="text-3xl font-bold text-gray-900 mb-2">智能问答</h1>
      <p class="text-gray-600">基于RAG技术，检索本地文档和网络内容，为你提供专业的雅思学习建议</p>
    </div>

    <!-- Question Input -->
    <el-card class="shadow-sm">
      <template #header>
        <div class="flex justify-between items-center">
          <span class="font-semibold">提问</span>
          <el-tag type="success" size="small">
            <el-icon class="mr-1"><Search /></el-icon>
            RAG检索增强
          </el-tag>
        </div>
      </template>

      <el-form @submit.prevent="handleSubmit">
        <el-form-item>
          <el-input
            v-model="question"
            type="textarea"
            :rows="4"
            placeholder="请输入您的雅思学习问题，例如：&#10;- 雅思口语Part 2如何准备？&#10;- 写作Task 2的议论文结构是什么？&#10;- 听力Section 4有哪些技巧？"
            :disabled="loading"
          />
        </el-form-item>

        <el-form-item>
          <div class="flex items-center justify-between w-full">
            <div class="flex items-center space-x-4">
              <el-checkbox v-model="useRag">使用RAG检索</el-checkbox>
              <el-select v-model="selectedModel" size="small" style="width: 150px">
                <el-option
                  v-for="model in models"
                  :key="model"
                  :label="model"
                  :value="model"
                />
              </el-select>
            </div>
            <el-button type="primary" @click="handleSubmit" :loading="loading">
              <el-icon v-if="!loading" class="mr-1"><Promotion /></el-icon>
              {{ loading ? '生成中...' : '提交问题' }}
            </el-button>
          </div>
        </el-form-item>
      </el-form>
    </el-card>

    <!-- Answer -->
    <el-card v-if="answer" class="shadow-sm">
      <template #header>
        <div class="flex justify-between items-center">
          <span class="font-semibold">回答</span>
          <div class="flex items-center space-x-2">
            <el-tag size="small">{{ responseModel }}</el-tag>
            <el-button size="small" @click="copyAnswer" text>
              <el-icon><DocumentCopy /></el-icon>
            </el-button>
          </div>
        </div>
      </template>

      <div class="markdown-content whitespace-pre-wrap">{{ answer }}</div>
    </el-card>

    <!-- Source Documents -->
    <el-card v-if="sources.length > 0" class="shadow-sm">
      <template #header>
        <span class="font-semibold">参考来源 ({{ sources.length }})</span>
      </template>

      <el-collapse>
        <el-collapse-item
          v-for="(source, index) in sources"
          :key="index"
          :title="`来源 ${index + 1}`"
        >
          <div class="text-sm text-gray-600 bg-gray-50 p-3 rounded">
            {{ source.content }}
          </div>
          <div v-if="source.metadata" class="text-xs text-gray-400 mt-2">
            {{ JSON.stringify(source.metadata) }}
          </div>
        </el-collapse-item>
      </el-collapse>
    </el-card>

    <!-- History -->
    <el-card v-if="history.length > 0" class="shadow-sm">
      <template #header>
        <div class="flex justify-between items-center">
          <span class="font-semibold">历史记录</span>
          <el-button size="small" @click="clearHistory" text type="danger">清空</el-button>
        </div>
      </template>

      <div class="space-y-3 max-h-60 overflow-y-auto">
        <div
          v-for="(item, index) in history"
          :key="index"
          class="p-3 bg-gray-50 rounded cursor-pointer hover:bg-gray-100"
          @click="loadHistoryItem(item)"
        >
          <p class="font-medium text-sm truncate">{{ item.question }}</p>
          <p class="text-xs text-gray-400 mt-1">{{ item.time }}</p>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Search, Promotion, DocumentCopy } from '@element-plus/icons-vue'
import { askQuestionStream, getModels, type SourceDocument } from '@/api/qa'
import dayjs from 'dayjs'

const question = ref('')
const answer = ref('')
const sources = ref<SourceDocument[]>([])
const loading = ref(false)
const useRag = ref(true)
const selectedModel = ref('deepseek-chat')
const responseModel = ref('')
const models = ref(['deepseek-chat'])

interface HistoryItem {
  question: string
  answer: string
  time: string
}
const history = ref<HistoryItem[]>([])

// 取消流式请求的函数
let cancelStream: (() => void) | null = null

onMounted(async () => {
  try {
    const result = await getModels()
    models.value = result.models
  } catch (error) {
    console.error('Failed to get models:', error)
  }
})

const handleSubmit = async () => {
  if (!question.value.trim()) {
    ElMessage.warning('请输入问题')
    return
  }

  // 如果有正在进行的请求，先取消
  if (cancelStream) {
    cancelStream()
    cancelStream = null
  }

  loading.value = true
  answer.value = ''
  sources.value = []

  try {
    // 使用流式API
    cancelStream = await askQuestionStream(
      {
        question: question.value,
        use_rag: useRag.value,
        model: selectedModel.value
      },
      {
        onMetadata: (metadata) => {
          // 接收元数据（来源文档、模型等）
          sources.value = metadata.source_documents || []
          responseModel.value = metadata.model
        },
        onContent: (content) => {
          // 流式接收内容，逐步更新答案
          answer.value += content
        },
        onComplete: () => {
          // 完成
          loading.value = false
          cancelStream = null

          // 添加到历史
          history.value.unshift({
            question: question.value,
            answer: answer.value,
            time: dayjs().format('MM-DD HH:mm')
          })

          // 限制历史记录数量
          if (history.value.length > 10) {
            history.value.pop()
          }

          ElMessage.success('回答生成成功')
        },
        onError: (error) => {
          // 错误处理
          loading.value = false
          cancelStream = null
          ElMessage.error('请求失败: ' + error.message)
        }
      }
    )
  } catch (error: any) {
    loading.value = false
    cancelStream = null
    ElMessage.error('请求失败，请检查后端服务是否运行')
  }
}

const copyAnswer = () => {
  navigator.clipboard.writeText(answer.value)
  ElMessage.success('已复制到剪贴板')
}

const loadHistoryItem = (item: HistoryItem) => {
  question.value = item.question
  answer.value = item.answer
}

const clearHistory = () => {
  history.value = []
  ElMessage.success('历史记录已清空')
}
</script>
