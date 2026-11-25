// axios 封装
import axios from 'axios'
import { ElMessage } from 'element-plus'
import router from '../router'

const request = axios.create({
  baseURL: '/',
  timeout: 30000
})

// 请求拦截：自动带上 token
request.interceptors.request.use(config => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// 响应拦截：业务码处理
request.interceptors.response.use(
  res => {
    const data = res.data
    if (data && typeof data === 'object' && 'code' in data) {
      if (data.code !== 200) {
        ElMessage.error(data.msg || '操作失败')
        return Promise.reject(data)
      }
    }
    return data
  },
  err => {
    if (err.response && err.response.status === 401) {
      ElMessage.warning('登录已过期，请重新登录')
      localStorage.removeItem('token')
      localStorage.removeItem('userInfo')
      router.push('/login')
    } else {
      ElMessage.error(err.message || '请求失败')
    }
    return Promise.reject(err)
  }
)

export default request
