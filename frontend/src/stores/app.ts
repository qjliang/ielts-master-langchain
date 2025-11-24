import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAppStore = defineStore('app', () => {
  const loading = ref(false)
  const selectedModel = ref('deepseek-chat')
  const availableModels = ref<string[]>(['deepseek-chat'])

  function setLoading(value: boolean) {
    loading.value = value
  }

  function setModel(model: string) {
    selectedModel.value = model
  }

  function setAvailableModels(models: string[]) {
    availableModels.value = models
  }

  return {
    loading,
    selectedModel,
    availableModels,
    setLoading,
    setModel,
    setAvailableModels
  }
})
