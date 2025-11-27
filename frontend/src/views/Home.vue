<template>
  <div class="space-y-8 animate-fade-in">
    <!-- Hero Section -->
    <section class="text-center py-12 bg-gradient-to-r from-primary-500 to-primary-700 rounded-2xl text-white">
      <h1 class="text-4xl md:text-5xl font-bold mb-4">IELTS Master</h1>
      <p class="text-xl md:text-2xl opacity-90 mb-6">基于 LangChain + RAG 的智能雅思学习助手</p>
      <p class="text-lg opacity-80">让AI成为你的专属雅思学习伙伴</p>
    </section>

    <!-- Features Grid -->
    <section class="grid md:grid-cols-3 gap-6">
      <el-card
        v-for="feature in features"
        :key="feature.title"
        class="cursor-pointer hover:shadow-lg transition-shadow duration-300"
        @click="$router.push(feature.path)"
      >
        <div class="text-center py-4">
          <div class="w-16 h-16 mx-auto mb-4 bg-primary-100 rounded-full flex items-center justify-center">
            <el-icon :size="32" class="text-primary-500">
              <component :is="feature.icon" />
            </el-icon>
          </div>
          <h3 class="text-xl font-semibold mb-2">{{ feature.title }}</h3>
          <p class="text-gray-600 text-sm">{{ feature.description }}</p>
          <el-tag class="mt-3" :type="feature.tagType" size="small">{{ feature.tag }}</el-tag>
        </div>
      </el-card>
    </section>

    <!-- Tech Stack -->
    <section class="bg-white rounded-xl p-6">
      <h2 class="text-2xl font-bold text-center mb-6">技术特点</h2>
      <div class="grid md:grid-cols-4 gap-4">
        <div v-for="tech in techStack" :key="tech.name" class="text-center p-4">
          <div class="text-3xl mb-2">{{ tech.icon }}</div>
          <h4 class="font-semibold">{{ tech.name }}</h4>
          <p class="text-sm text-gray-500">{{ tech.desc }}</p>
        </div>
      </div>
    </section>

    <!-- Quick Start -->
    <!-- <section class="bg-gray-800 text-white rounded-xl p-6">
      <h2 class="text-xl font-bold mb-4">快速开始</h2>
      <div class="space-y-3 font-mono text-sm">
        <p class="text-gray-400"># 1. 配置API Key</p>
        <code class="block bg-gray-900 p-2 rounded">cp .env.example .env && vim .env</code>
        <p class="text-gray-400 mt-4"># 2. 启动后端服务</p>
        <code class="block bg-gray-900 p-2 rounded">cd backend && ./start.sh</code>
        <p class="text-gray-400 mt-4"># 3. 启动前端服务</p>
        <code class="block bg-gray-900 p-2 rounded">cd frontend && npm run dev</code>
      </div>
    </section> -->
  </div>
</template>

<script setup lang="ts">
import { ChatDotRound, Switch, Calendar, Document } from '@element-plus/icons-vue'

const features = [
  {
    title: '智能问答',
    description: '基于RAG技术的雅思学习问答，检索本地文档和网络内容，提供专业回答',
    icon: ChatDotRound,
    path: '/qa',
    tag: 'RAG增强',
    tagType: 'success'
  },
  {
    title: '智能翻译',
    description: '专注于雅思领域的英汉互译，支持上下文理解和专业术语翻译',
    icon: Switch,
    path: '/translation',
    tag: '双向翻译',
    tagType: 'primary'
  },
  {
    title: '每日推荐',
    description: '每天推送高质量的IELTS对话和学术文章，助力听说读写全面提升',
    icon: Calendar,
    path: '/daily',
    tag: 'Band 7-9',
    tagType: 'warning'
  }
]

const techStack = [
  { name: 'LangChain', desc: 'AI编排框架', icon: '🦜' },
  { name: 'DeepSeek', desc: '大语言模型', icon: '🤖' },
  { name: 'RAG', desc: '检索增强生成', icon: '🔍' },
  { name: 'Vue 3', desc: '现代前端框架', icon: '💚' }
]
</script>
