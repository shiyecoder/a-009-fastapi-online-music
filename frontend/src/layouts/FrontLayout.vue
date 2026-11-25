<script setup>
// 前台布局：顶部导航 + 内容区 + 底部播放条
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '../store/user'
import PlayerBar from '../components/PlayerBar.vue'

const router = useRouter()
const route = useRoute()
const user = useUserStore()

const navs = [
  { path: '/home', name: '发现音乐' },
  { path: '/songs', name: '歌曲' },
  { path: '/playlists', name: '歌单' },
  { path: '/singers', name: '歌手' }
]

function go(p) { router.push(p) }
function logout() {
  user.logout()
  router.push('/login')
}
</script>

<template>
  <div class="front-layout">
    <header class="top-bar">
      <div class="top-bar-inner">
        <div class="logo" @click="go('/home')">
          <span class="dot"></span>
          <span class="brand">云听音乐</span>
        </div>
        <nav class="nav">
          <a v-for="n in navs" :key="n.path"
             :class="{ active: route.path.startsWith(n.path) }"
             @click="go(n.path)">{{ n.name }}</a>
        </nav>
        <div class="right">
          <template v-if="user.userInfo">
            <el-dropdown>
              <span class="user-info">
                <el-avatar :size="32" :src="user.userInfo.avatar" />
                <span class="nick">{{ user.userInfo.nickname || user.userInfo.username }}</span>
              </span>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item @click="go('/me')">个人中心</el-dropdown-item>
                  <el-dropdown-item v-if="user.userInfo.role_code !== 'user'" @click="go('/admin')">后台管理</el-dropdown-item>
                  <el-dropdown-item divided @click="logout">退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
          <template v-else>
            <el-button text @click="go('/login')">登录</el-button>
            <el-button type="primary" size="small" @click="go('/register')">注册</el-button>
          </template>
        </div>
      </div>
    </header>
    <main class="main">
      <router-view />
    </main>
    <PlayerBar />
  </div>
</template>

<style scoped>
.front-layout { min-height: 100vh; padding-bottom: 80px; background: #f5f5f5; }
.top-bar {
  height: 64px;
  background: #1f1f1f;
  color: #fff;
  position: sticky;
  top: 0;
  z-index: 100;
}
.top-bar-inner {
  max-width: 1200px;
  height: 100%;
  margin: 0 auto;
  padding: 0 20px;
  display: flex;
  align-items: center;
}
.logo { display: flex; align-items: center; cursor: pointer; }
.logo .dot { width: 28px; height: 28px; border-radius: 50%; background: var(--primary); display: inline-block; margin-right: 10px; }
.brand { font-size: 18px; font-weight: 600; letter-spacing: 1px; }
.nav { display: flex; gap: 28px; margin-left: 60px; flex: 1; }
.nav a { color: #ddd; cursor: pointer; padding: 6px 4px; border-bottom: 2px solid transparent; font-size: 14px; }
.nav a:hover { color: #fff; }
.nav a.active { color: var(--primary); border-bottom-color: var(--primary); font-weight: 600; }
.right { display: flex; align-items: center; gap: 10px; }
.user-info { display: flex; align-items: center; gap: 8px; cursor: pointer; color: #fff; }
.nick { font-size: 14px; }
.main { max-width: 1200px; margin: 0 auto; padding: 20px; }
</style>
