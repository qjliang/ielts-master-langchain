# IELTS Master LangChain - Frontend

Vue 3 + TypeScript + Vite + Tailwind CSS + Element Plus 前端应用

## 技术栈

- **Vue 3.4** - 组合式 API
- **TypeScript 5.3** - 类型安全
- **Vite 5.0** - 快速构建工具
- **Tailwind CSS 3.4** - 实用优��的CSS框架
- **Element Plus 2.5** - Vue 3 UI组件库
- **Pinia** - 状态管理
- **Vue Router 4** - 路由管理
- **Axios** - HTTP客户端

## 项目结构

```
frontend/
├── src/
│   ├── api/                 # API调用层
│   │   ├── client.ts        # Axios客户端配置
│   │   ├── qa.ts           # 问答API
│   │   ├── translation.ts   # 翻译API
│   │   └── recommendation.ts # 推荐API
│   ├── components/          # 可复用组件
│   ├── router/
│   │   └── index.ts        # 路由配置
│   ├── stores/
│   │   └── app.ts          # 应用状态
│   ├── views/               # 页面组件
│   │   ├── Home.vue        # 首页
│   │   ├── QA.vue          # 智能问答
│   │   ├── Translation.vue  # 智能翻译
│   │   └── Daily.vue       # 每日推荐
│   ├── App.vue             # 根组件
│   ├── main.ts             # 应用入口
│   └── style.css           # 全局样式
├── public/                  # 静态资源
├── index.html
├── package.json
├── vite.config.ts
├── tailwind.config.js
├── postcss.config.js
└── tsconfig.json
```

## 快速开始

### 安装依赖

```bash
npm install
```

### 开发服务器

```bash
npm run dev
```

访问 http://localhost:5173

### 构建生产版本

```bash
npm run build
```

### 预览生产构建

```bash
npm run preview
```

## 功能特性

### 1. 智能问答 (QA)
- RAG检索增强问答
- 多模型支持
- 源文档展示
- 历史记录管理
- Markdown渲染

### 2. 智能翻译 (Translation)
- 英汉双向翻译
- 自动语言检测
- 上下文支持
- 常用短语快速输入
- 一键复制

### 3. 每日推荐 (Daily)
- 高质量IELTS对话
- 学术文章推荐
- 文本朗读功能
- 学习进度追踪
- 内容刷新

## 开发指南

### 添加新页面

1. 在 `src/views/` 创建新组件
2. 在 `src/router/index.ts` 添加路由
3. 在 `src/App.vue` 添加导航链接

```typescript
// router/index.ts
{
  path: '/new-page',
  name: 'NewPage',
  component: () => import('@/views/NewPage.vue')
}
```

### 添加新API

在 `src/api/` 创建新的API服务文件:

```typescript
// api/newService.ts
import apiClient from './client'

export interface NewRequest {
  // 定义请求类型
}

export interface NewResponse {
  // 定义响应类型
}

export async function newApiCall(data: NewRequest): Promise<NewResponse> {
  return apiClient.post('/new-endpoint', data)
}
```

### 使用状态管理

```typescript
import { useAppStore } from '@/stores/app'

const appStore = useAppStore()
appStore.setLoading(true)
```

## 样式定制

### Tailwind CSS

编辑 `tailwind.config.js`:

```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#f0f9ff',
          100: '#e0f2fe',
          // ... 自定义颜色
        }
      }
    }
  }
}
```

### Element Plus 主题

在 `main.ts` 中配置:

```typescript
import ElementPlus from 'element-plus'
import 'element-plus/theme-chalk/index.css'

app.use(ElementPlus, {
  locale: zhCn,
  size: 'default',
  zIndex: 3000
})
```

## 环境变量

创建 `.env` 文件:

```env
VITE_API_BASE_URL=http://localhost:8000
VITE_APP_TITLE=IELTS Master
```

使用:

```typescript
const apiUrl = import.meta.env.VITE_API_BASE_URL
```

## 代码规范

### TypeScript

- 使用 `interface` 定义类型
- 避免使用 `any`
- 优先使用类型推导

### Vue组件

- 使用 `<script setup>` 语法
- 组件名使用 PascalCase
- Props 和 Emits 使用 TypeScript 类型

```vue
<script setup lang="ts">
interface Props {
  title: string
  count?: number
}

const props = withDefaults(defineProps<Props>(), {
  count: 0
})
</script>
```

## 性能优化

### 路由懒加载

```typescript
{
  path: '/qa',
  component: () => import('@/views/QA.vue')
}
```

### 组件异步加载

```typescript
import { defineAsyncComponent } from 'vue'

const AsyncComp = defineAsyncComponent(() => import('./components/AsyncComp.vue'))
```

### 图片优化

使用 `<img>` 标签的 `loading="lazy"` 属性

## 调试

### Vue Devtools

安装 Vue Devtools 浏览器扩展进行调试

### 网络请��

查看 `src/api/client.ts` 中的请求拦截器

```typescript
apiClient.interceptors.request.use((config) => {
  console.log('Request:', config)
  return config
})
```

## 部署

### Vercel

```bash
npm run build
vercel --prod
```

### Nginx

```nginx
server {
    listen 80;
    server_name your-domain.com;
    root /path/to/dist;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://localhost:8000;
    }
}
```

## 浏览器支持

- Chrome >= 87
- Firefox >= 78
- Safari >= 14
- Edge >= 88

## 常见问题

### 1. 端口被占用

修改 `vite.config.ts`:

```typescript
server: {
  port: 3000
}
```

### 2. API跨域问题

检查 `vite.config.ts` 中的代理配置

### 3. 样式不生效

确保已导入 Tailwind CSS 和 Element Plus 样式:

```typescript
import './style.css'
import 'element-plus/dist/index.css'
```

## 许可证

MIT
