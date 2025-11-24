<template>
  <el-config-provider :locale="zhCn">
    <div class="min-h-screen bg-gray-50">
      <!-- Header -->
      <header class="bg-white shadow-sm border-b sticky top-0 z-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div class="flex justify-between items-center h-16">
            <!-- Logo -->
            <router-link to="/" class="flex items-center space-x-3">
              <div class="w-10 h-10 bg-primary-500 rounded-lg flex items-center justify-center">
                <span class="text-white font-bold text-xl">I</span>
              </div>
              <span class="text-xl font-bold text-gray-900">IELTS Master</span>
            </router-link>

            <!-- Navigation -->
            <nav class="hidden md:flex space-x-8">
              <router-link
                v-for="item in navItems"
                :key="item.path"
                :to="item.path"
                class="text-gray-600 hover:text-primary-600 px-3 py-2 text-sm font-medium transition-colors"
                active-class="text-primary-600"
              >
                <el-icon class="mr-1"><component :is="item.icon" /></el-icon>
                {{ item.name }}
              </router-link>
            </nav>

            <!-- Mobile menu button -->
            <el-button class="md:hidden" @click="mobileMenuOpen = !mobileMenuOpen" text>
              <el-icon :size="24"><Menu /></el-icon>
            </el-button>
          </div>
        </div>

        <!-- Mobile menu -->
        <div v-if="mobileMenuOpen" class="md:hidden border-t">
          <div class="px-2 pt-2 pb-3 space-y-1">
            <router-link
              v-for="item in navItems"
              :key="item.path"
              :to="item.path"
              class="block px-3 py-2 text-base font-medium text-gray-600 hover:text-primary-600 hover:bg-gray-50 rounded-md"
              @click="mobileMenuOpen = false"
            >
              {{ item.name }}
            </router-link>
          </div>
        </div>
      </header>

      <!-- Main content -->
      <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </main>

      <!-- Footer -->
      <footer class="bg-white border-t mt-auto">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div class="flex flex-col md:flex-row justify-between items-center">
            <p class="text-gray-500 text-sm">
              IELTS Master LangChain - 基于AI的智能雅思学习系统
            </p>
            <p class="text-gray-400 text-sm mt-2 md:mt-0">
              Powered by LangChain + DeepSeek
            </p>
          </div>
        </div>
      </footer>
    </div>
  </el-config-provider>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import zhCn from 'element-plus/dist/locale/zh-cn.mjs'
import { Menu, ChatDotRound, Switch, Calendar } from '@element-plus/icons-vue'

const mobileMenuOpen = ref(false)

const navItems = [
  { name: '首页', path: '/', icon: 'HomeFilled' },
  { name: '智能问答', path: '/qa', icon: 'ChatDotRound' },
  { name: '智能翻译', path: '/translation', icon: 'Switch' },
  { name: '每日推荐', path: '/daily', icon: 'Calendar' },
]
</script>
