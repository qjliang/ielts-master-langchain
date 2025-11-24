<template>
  <div class="max-w-5xl mx-auto space-y-6 animate-fade-in">
    <!-- Header -->
    <div class="text-center mb-8">
      <h1 class="text-3xl font-bold text-gray-900 mb-2">每日推荐</h1>
      <p class="text-gray-600">每天为你推荐高质量的IELTS学习内容，助力全面提升</p>
    </div>

    <!-- Loading -->
    <div v-if="loading" class="flex items-center justify-center py-24">
      <el-icon class="is-loading mr-2" :size="32"><Loading /></el-icon>
      <span class="text-lg">加载中...</span>
    </div>

    <!-- Content -->
    <div v-else-if="recommendation" class="space-y-6">
      <!-- Date and Refresh -->
      <el-card class="shadow-sm bg-primary-50 border-primary-200">
        <div class="flex justify-between items-center">
          <div class="flex items-center space-x-2">
            <el-icon :size="20" class="text-primary-600"><Calendar /></el-icon>
            <span class="text-lg font-semibold">{{ formattedDate }}</span>
          </div>
          <el-button @click="refreshContent" :loading="refreshing" size="small">
            <el-icon class="mr-1"><Refresh /></el-icon>
            刷新推荐
          </el-button>
        </div>
      </el-card>

      <!-- Tip of the Day -->
      <el-alert
        :title="recommendation.tip_of_the_day"
        type="success"
        show-icon
        :closable="false"
      />

      <!-- Dialogue -->
      <el-card class="shadow-sm">
        <template #header>
          <div class="flex justify-between items-center">
            <div class="flex items-center space-x-2">
              <el-icon :size="20"><ChatDotRound /></el-icon>
              <span class="font-semibold">高质量对话</span>
            </div>
            <el-tag type="warning">{{ recommendation.dialogue.level }}</el-tag>
          </div>
        </template>

        <div class="space-y-4">
          <div class="flex items-center space-x-2">
            <el-tag size="small" type="info">话题</el-tag>
            <span class="font-medium">{{ recommendation.dialogue.topic }}</span>
          </div>

          <el-divider />

          <div class="bg-gray-50 p-4 rounded-lg whitespace-pre-wrap leading-relaxed">
            {{ recommendation.dialogue.content }}
          </div>

          <div class="flex justify-end space-x-2">
            <el-button size="small" @click="copyDialogue">
              <el-icon><DocumentCopy /></el-icon>
              复制
            </el-button>
            <el-button size="small" @click="speakDialogue" type="primary">
              <el-icon><Microphone /></el-icon>
              朗读
            </el-button>
          </div>
        </div>
      </el-card>

      <!-- Article -->
      <el-card class="shadow-sm">
        <template #header>
          <div class="flex justify-between items-center">
            <div class="flex items-center space-x-2">
              <el-icon :size="20"><Reading /></el-icon>
              <span class="font-semibold">学术文章</span>
            </div>
            <div class="flex items-center space-x-2">
              <el-tag type="success">{{ recommendation.article.level }}</el-tag>
              <el-tag size="small">{{ recommendation.article.word_count }} words</el-tag>
            </div>
          </div>
        </template>

        <div class="space-y-4">
          <div class="flex items-center space-x-2">
            <el-tag size="small" type="info">主题</el-tag>
            <span class="font-medium">{{ recommendation.article.topic }}</span>
          </div>

          <el-divider />

          <div class="prose max-w-none bg-gray-50 p-4 rounded-lg whitespace-pre-wrap leading-relaxed">
            {{ recommendation.article.content }}
          </div>

          <div class="flex justify-end space-x-2">
            <el-button size="small" @click="copyArticle">
              <el-icon><DocumentCopy /></el-icon>
              复制
            </el-button>
            <el-button size="small" @click="speakArticle" type="primary">
              <el-icon><Microphone /></el-icon>
              朗读
            </el-button>
          </div>
        </div>
      </el-card>

      <!-- Study Progress -->
      <el-card class="shadow-sm">
        <template #header>
          <span class="font-semibold">今日学习进度</span>
        </template>

        <div class="grid grid-cols-3 gap-4 text-center">
          <div>
            <div class="text-2xl font-bold text-primary-600">1/1</div>
            <div class="text-sm text-gray-500">对话阅读</div>
          </div>
          <div>
            <div class="text-2xl font-bold text-primary-600">1/1</div>
            <div class="text-sm text-gray-500">文章阅读</div>
          </div>
          <div>
            <div class="text-2xl font-bold text-success-600">100%</div>
            <div class="text-sm text-gray-500">完成度</div>
          </div>
        </div>
      </el-card>
    </div>

    <!-- Error -->
    <el-empty v-else description="加载失败，请刷新重试" />
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import {
  Calendar,
  Refresh,
  ChatDotRound,
  Reading,
  DocumentCopy,
  Microphone,
  Loading
} from '@element-plus/icons-vue'
import { getDailyRecommendation, refreshRecommendation, type DailyRecommendation } from '@/api/recommendation'
import dayjs from 'dayjs'

const loading = ref(false)
const refreshing = ref(false)
const recommendation = ref<DailyRecommendation | null>(null)

const formattedDate = computed(() => {
  if (!recommendation.value) return ''
  return dayjs(recommendation.value.date).format('YYYY年MM月DD日')
})

onMounted(() => {
  loadRecommendation()
})

const loadRecommendation = async () => {
  loading.value = true
  try {
    recommendation.value = await getDailyRecommendation()
    ElMessage.success('加载成功')
  } catch (error) {
    ElMessage.error('加载失败，请检查后端服务')
  } finally {
    loading.value = false
  }
}

const refreshContent = async () => {
  refreshing.value = true
  try {
    recommendation.value = await refreshRecommendation()
    ElMessage.success('内容已刷新')
  } catch (error) {
    ElMessage.error('刷新失败')
  } finally {
    refreshing.value = false
  }
}

const copyDialogue = () => {
  if (recommendation.value) {
    navigator.clipboard.writeText(recommendation.value.dialogue.content)
    ElMessage.success('已复制对话内容')
  }
}

const copyArticle = () => {
  if (recommendation.value) {
    navigator.clipboard.writeText(recommendation.value.article.content)
    ElMessage.success('已复制文章内容')
  }
}

const speakDialogue = () => {
  if (recommendation.value && 'speechSynthesis' in window) {
    const utterance = new SpeechSynthesisUtterance(recommendation.value.dialogue.content)
    utterance.lang = 'en-US'
    utterance.rate = 0.9
    window.speechSynthesis.speak(utterance)
    ElMessage.success('开始朗读')
  } else {
    ElMessage.warning('您的浏览器不支持语音合成')
  }
}

const speakArticle = () => {
  if (recommendation.value && 'speechSynthesis' in window) {
    const utterance = new SpeechSynthesisUtterance(recommendation.value.article.content)
    utterance.lang = 'en-US'
    utterance.rate = 0.9
    window.speechSynthesis.speak(utterance)
    ElMessage.success('���始朗读')
  } else {
    ElMessage.warning('您的浏览器不支持语音合成')
  }
}
</script>
