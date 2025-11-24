# Vue 3 前端快速创建指南

## 🚀 一键创建前端项目

在项目根目录执行以下命令：

```bash
cd ielts-master-langchain/frontend

# 使用Vite创建Vue 3 + TypeScript项目
npm create vite@latest . -- --template vue-ts

# 安装依赖
npm install

# 安装UI框架和工具库
npm install element-plus
npm install @element-plus/icons-vue
npm install vue-router@4
npm install pinia
npm install axios
npm install @vueuse/core

# 安装Tailwind CSS
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p

# 安装其他工具
npm install markdown-it
npm install highlight.js
npm install dayjs

# 启动开发服务器
npm run dev
```

## 📁 推荐的项目结构

```
frontend/
├── src/
│   ├── api/                  # API调用
│   │   ├── client.ts        # Axios配置
│   │   ├── qa.ts            # 问答API
│   │   ├── translation.ts   # 翻译API
│   │   └── recommendation.ts # 推荐API
│   │
│   ├── views/               # 页面组件
│   │   ├── Home.vue        # 首页
│   │   ├── QA.vue          # 问答页
│   │   ├── Translation.vue # 翻译页
│   │   └── Daily.vue       # 每日推荐页
│   │
│   ├── components/          # 通用组件
│   │   ├── Header.vue
│   │   ├── Footer.vue
│   │   └── MarkdownRenderer.vue
│   │
│   ├── stores/              # Pinia状态管理
│   │   ├── app.ts
│   │   └── user.ts
│   │
│   ├── router/              # 路由配置
│   │   └── index.ts
│   │
│   ├── types/               # TypeScript类型
│   │   ├── api.ts
│   │   └── models.ts
│   │
│   ├── utils/               # 工具函数
│   │   └── helpers.ts
│   │
│   ├── App.vue
│   └── main.ts
│
├── public/
├── index.html
├── package.json
├── vite.config.ts
├── tsconfig.json
└── tailwind.config.js
```

## 🎨 Tailwind CSS 配置

编辑 `tailwind.config.js`:

```js
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#eff6ff',
          500: '#3b82f6',
          600: '#2563eb',
          700: '#1d4ed8',
        }
      }
    },
  },
  plugins: [],
}
```

在 `src/main.ts` 中导入 Tailwind:

```ts
import './style.css'
```

创建 `src/style.css`:

```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

## 🔌 Axios API客户端配置

创建 `src/api/client.ts`:

```typescript
import axios from 'axios'

const apiClient = axios.create({
  baseURL: 'http://localhost:8000/api',
  timeout: 30000,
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
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

export default apiClient
```

## 🛣️ Vue Router配置

创建 `src/router/index.ts`:

```typescript
import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'Home',
      component: Home
    },
    {
      path: '/qa',
      name: 'QA',
      component: () => import('../views/QA.vue')
    },
    {
      path: '/translation',
      name: 'Translation',
      component: () => import('../views/Translation.vue')
    },
    {
      path: '/daily',
      name: 'Daily',
      component: () => import('../views/Daily.vue')
    }
  ]
})

export default router
```

## 💾 Pinia状态管理

创建 `src/stores/app.ts`:

```typescript
import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAppStore = defineStore('app', () => {
  const loading = ref(false)
  const selectedModel = ref('deepseek-chat')

  function setLoading(value: boolean) {
    loading.value = value
  }

  function setModel(model: string) {
    selectedModel.value = model
  }

  return {
    loading,
    selectedModel,
    setLoading,
    setModel
  }
})
```

## 📄 示例页面组件

创建 `src/views/QA.vue`:

```vue
<template>
  <div class="max-w-4xl mx-auto p-6">
    <el-card class="mb-4">
      <template #header>
        <div class="flex justify-between items-center">
          <span class="text-xl font-bold">智能问答</span>
          <el-tag type="success">RAG检索增强</el-tag>
        </div>
      </template>

      <el-form @submit.prevent="handleSubmit">
        <el-form-item label="您的问题">
          <el-input
            v-model="question"
            type="textarea"
            :rows="4"
            placeholder="请输入您的雅思学习问题..."
          />
        </el-form-item>

        <el-form-item>
          <el-button type="primary" @click="handleSubmit" :loading="loading">
            提交问题
          </el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card v-if="answer">
      <template #header>
        <span class="font-bold">回答</span>
      </template>
      <div v-html="answer" class="prose max-w-none"></div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { askQuestion } from '../api/qa'
import { ElMessage } from 'element-plus'

const question = ref('')
const answer = ref('')
const loading = ref(false)

const handleSubmit = async () => {
  if (!question.value.trim()) {
    ElMessage.warning('请输入问题')
    return
  }

  loading.value = true
  try {
    const result = await askQuestion({
      question: question.value,
      use_rag: true
    })
    answer.value = result.answer
    ElMessage.success('回答生成成功')
  } catch (error) {
    ElMessage.error('请求失败，请重试')
  } finally {
    loading.value = false
  }
}
</script>
```

## 🎯 API调用示例

创建 `src/api/qa.ts`:

```typescript
import apiClient from './client'

export interface QuestionRequest {
  question: string
  use_rag: boolean
  model?: string
}

export interface QuestionResponse {
  answer: string
  source_documents: Array<{
    content: string
    metadata: Record<string, any>
  }>
  model: string
  rag_enabled: boolean
}

export async function askQuestion(data: QuestionRequest): Promise<QuestionResponse> {
  return apiClient.post('/qa/ask', data)
}

export async function searchDocuments(query: string, topK: number = 5) {
  return apiClient.post('/qa/search', { query, top_k: topK })
}
```

## 🚀 启动开发

```bash
npm run dev
```

访问: http://localhost:5173

## ✨ 完整的main.ts配置

```typescript
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import './style.css'

import App from './App.vue'
import router from './router'

const app = createApp(App)
const pinia = createPinia()

app.use(pinia)
app.use(router)
app.use(ElementPlus)

app.mount('#app')
```

---

**前端项目将与后端API完美配合！**
