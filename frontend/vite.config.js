import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// Vite 配置
export default defineConfig({
  plugins: [vue()],
  server: {
    host: '0.0.0.0',
    port: 5171,
    proxy: {
      // 后端接口
      '/api': {
        target: 'http://localhost:8081',
        changeOrigin: true
      },
      // 静态上传资源
      '/uploads': {
        target: 'http://localhost:8081',
        changeOrigin: true
      }
    }
  }
})
