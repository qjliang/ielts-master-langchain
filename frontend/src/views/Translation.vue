<template>
  <div class="max-w-6xl mx-auto space-y-6 animate-fade-in">
    <!-- Header -->
    <div class="text-center mb-8">
      <h1 class="text-3xl font-bold text-gray-900 mb-2">智能翻译</h1>
      <p class="text-gray-600">专注于雅思领域的专业翻译，支持英汉互译和上下文理解</p>
    </div>

    <!-- Translation Container -->
    <div class="grid md:grid-cols-2 gap-4">
      <!-- Source Text -->
      <el-card class="shadow-sm">
        <template #header>
          <div class="flex justify-between items-center">
            <span class="font-semibold">原文</span>
            <el-button size="small" @click="clearSource" text>清空</el-button>
          </div>
        </template>

        <el-input
          v-model="sourceText"
          type="textarea"
          :rows="12"
          placeholder="请输入要翻译的文本...&#10;&#10;支持:&#10;- 英译中&#10;- 中译英&#10;- 自动检测语言"
          :disabled="loading"
        />

        <div class="mt-4 text-sm text-gray-500">
          字数: {{ sourceText.length }}
        </div>
      </el-card>

      <!-- Translated Text -->
      <el-card class="shadow-sm bg-gray-50">
        <template #header>
          <div class="flex justify-between items-center">
            <span class="font-semibold">译文</span>
            <el-button size="small" @click="copyTranslation" :disabled="!translatedText" text>
              <el-icon><DocumentCopy /></el-icon>
              复制
            </el-button>
          </div>
        </template>

        <div v-if="loading" class="flex items-center justify-center h-64">
          <el-icon class="is-loading mr-2" :size="24"><Loading /></el-icon>
          <span>翻译中...</span>
        </div>

        <div v-else-if="translatedText" class="whitespace-pre-wrap min-h-64">
          {{ translatedText }}
        </div>

        <div v-else class="text-gray-400 text-center py-24">
          译文将显示在这里
        </div>

        <div v-if="translatedText" class="mt-4 flex items-center justify-between text-sm">
          <div class="text-gray-500">
            字数: {{ translatedText.length }}
          </div>
          <el-tag size="small">
            {{ languageInfo.source }} → {{ languageInfo.target }}
          </el-tag>
        </div>
      </el-card>
    </div>

    <!-- Controls -->
    <el-card class="shadow-sm">
      <div class="flex items-center justify-between flex-wrap gap-4">
        <div class="flex items-center space-x-4">
          <el-select v-model="sourceLang" style="width: 120px" size="large">
            <el-option label="自动检测" value="auto" />
            <el-option label="英文" value="en" />
            <el-option label="中文" value="zh" />
          </el-select>

          <el-button @click="swapLanguages" circle>
            <el-icon><Switch /></el-icon>
          </el-button>

          <el-input
            v-model="context"
            placeholder="可选：添加上下文信息"
            style="width: 300px"
            clearable
          />
        </div>

        <el-button
          type="primary"
          size="large"
          @click="handleTranslate"
          :loading="loading"
          :disabled="!sourceText.trim()"
        >
          <el-icon v-if="!loading" class="mr-1"><Promotion /></el-icon>
          {{ loading ? '翻译中...' : '开始翻译' }}
        </el-button>
      </div>
    </el-card>

    <!-- Quick Phrases -->
    <el-card class="shadow-sm">
      <template #header>
        <span class="font-semibold">常用短语</span>
      </template>

      <div class="grid grid-cols-2 md:grid-cols-4 gap-2">
        <el-button
          v-for="phrase in commonPhrases"
          :key="phrase"
          size="small"
          @click="sourceText = phrase"
          text
        >
          {{ phrase }}
        </el-button>
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import { Switch, Promotion, DocumentCopy, Loading } from '@element-plus/icons-vue'
import { translateStream } from '@/api/translation'

const sourceText = ref('')
const translatedText = ref('')
const loading = ref(false)
const sourceLang = ref('auto')
const context = ref('')

const languageInfo = ref({
  source: '',
  target: ''
})

// 取消流式请求的函数
let cancelStream: (() => void) | null = null

const commonPhrases = [
  'How are you?',
  'Thank you very much',
  '你好吗？',
  '非常感谢',
  'I would like to...',
  'Could you please...',
  '我想要...',
  '你能帮我...'
]

const handleTranslate = async () => {
  if (!sourceText.value.trim()) {
    ElMessage.warning('请输入要翻译的文本')
    return
  }

  // 如果有正在进行的请求，先取消
  if (cancelStream) {
    cancelStream()
    cancelStream = null
  }

  loading.value = true
  translatedText.value = ''

  try {
    // 使用流式API
    cancelStream = await translateStream(
      {
        text: sourceText.value,
        source_lang: sourceLang.value,
        context: context.value
      },
      {
        onMetadata: (metadata) => {
          // 接收元数据（语言信息等）
          languageInfo.value = {
            source: metadata.source_language === 'en' ? '英文' : '中文',
            target: metadata.target_language === 'en' ? '英文' : '中文'
          }
        },
        onContent: (content) => {
          // 流式接收翻译内容
          translatedText.value += content
        },
        onComplete: () => {
          // 完成
          loading.value = false
          cancelStream = null
          ElMessage.success('翻译完成')
        },
        onError: (error) => {
          // 错误处理
          loading.value = false
          cancelStream = null
          ElMessage.error('翻译失败: ' + error.message)
        }
      }
    )
  } catch (error: any) {
    loading.value = false
    cancelStream = null
    ElMessage.error('翻译失败，请检查后端服务')
  }
}

const copyTranslation = () => {
  navigator.clipboard.writeText(translatedText.value)
  ElMessage.success('已复制到剪贴板')
}

const clearSource = () => {
  sourceText.value = ''
  translatedText.value = ''
}

const swapLanguages = () => {
  if (sourceLang.value !== 'auto') {
    sourceLang.value = sourceLang.value === 'en' ? 'zh' : 'en'
  }
  // 交换源文本和译文
  const temp = sourceText.value
  sourceText.value = translatedText.value
  translatedText.value = temp
}
</script>
