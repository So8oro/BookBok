import { createApp } from 'vue'
import { createPinia } from 'pinia'
import piniaPluginPersistedstate from 'pinia-plugin-persistedstate'
import vue3GoogleLogin from 'vue3-google-login'

import App from './App.vue'
import router from './router'

const app = createApp(App)

const pinia = createPinia()
pinia.use(piniaPluginPersistedstate)

app.use(pinia)
app.use(router)

// Google OAuth 설정
const googleClientId = import.meta.env.VITE_GOOGLE_CLIENT_ID
if (googleClientId && googleClientId !== '여기에_실제_구글_클라이언트_ID_입력') {
  app.use(vue3GoogleLogin, {
    clientId: googleClientId
  })
} else {
  console.warn('⚠️ Google OAuth 클라이언트 ID가 설정되지 않았습니다. .env 파일에 VITE_GOOGLE_CLIENT_ID를 설정해주세요.')
}

app.mount('#app')