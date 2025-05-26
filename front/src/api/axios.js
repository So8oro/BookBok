import axios from 'axios'

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000/api/v1/',
})

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// 새 axios 인스턴스를 만들어서 refresh 요청에는 인터셉터가 안 타게 함
const rawAxios = axios.create()

api.interceptors.response.use(
  (res) => res,
  async (err) => {
    const originalRequest = err.config

    if (
      err.response?.status === 401 &&
      !originalRequest._retry &&
      !originalRequest.url.includes('/token/refresh/')
    ) {
      originalRequest._retry = true
      const refresh = localStorage.getItem('refresh')

      if (refresh) {
        try {
          const res = await rawAxios.post('http://127.0.0.1:8000/api/v1/token/refresh/', {
            refresh: refresh,
          })

          const newAccess = res.data.access
          localStorage.setItem('access', newAccess)

          originalRequest.headers.Authorization = `Bearer ${newAccess}`
          return api(originalRequest)
        } catch (refreshErr) {
          localStorage.clear()
          alert('세션이 만료되었습니다. 다시 로그인해주세요.')
          window.location.href = '/login'
          return Promise.reject(refreshErr)
        }
      }
    }

    return Promise.reject(err)
  }
)

export default api
