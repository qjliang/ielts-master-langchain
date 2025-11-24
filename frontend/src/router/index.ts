import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'Home',
      component: () => import('@/views/Home.vue'),
      meta: { title: '首页' }
    },
    {
      path: '/qa',
      name: 'QA',
      component: () => import('@/views/QA.vue'),
      meta: { title: '智能问答' }
    },
    {
      path: '/translation',
      name: 'Translation',
      component: () => import('@/views/Translation.vue'),
      meta: { title: '智能翻译' }
    },
    {
      path: '/daily',
      name: 'Daily',
      component: () => import('@/views/Daily.vue'),
      meta: { title: '每日推荐' }
    }
  ]
})

// 路由守卫 - 设置页面标题
router.beforeEach((to, _from, next) => {
  document.title = `${to.meta.title || 'IELTS Master'} - IELTS Master`
  next()
})

export default router
