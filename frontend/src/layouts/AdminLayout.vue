<script setup>
// 后台布局：左侧菜单（动态） + 顶部 + 内容
import { ref, onMounted, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '../store/user'
import { apiMenuMy, apiMe } from '../api'
import PlayerBar from '../components/PlayerBar.vue'
import { Headset } from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()
const user = useUserStore()
const menus = ref([])

async function loadMenus() {
  const res = await apiMenuMy()
  menus.value = res.data || []
}
async function refreshMe() {
  try {
    const res = await apiMe()
    user.setUserInfo({ ...user.userInfo, ...res.data })
  } catch (e) {}
}

onMounted(() => {
  loadMenus()
  refreshMe()
})

const activePath = computed(() => route.path)

function logout() {
  user.logout()
  router.push('/login')
}
function goFront() { router.push('/home') }
</script>

<template>
  <el-container class="admin-layout">
    <el-aside width="220px" class="aside">
      <div class="logo">
        <span class="logo-icon">
          <el-icon><Headset /></el-icon>
        </span>
        <span class="logo-text">云听管理后台</span>
      </div>
      <el-menu :default-active="activePath" router class="menu" background-color="#1f1f1f" text-color="#ddd" active-text-color="#ffffff">
        <template v-for="m in menus" :key="m.id">
          <el-sub-menu v-if="m.children && m.children.length" :index="'sub' + m.id">
            <template #title>
              <el-icon v-if="m.icon"><component :is="m.icon" /></el-icon>
              <span>{{ m.name }}</span>
            </template>
            <el-menu-item v-for="c in m.children" :key="c.id" :index="c.path">
              <el-icon v-if="c.icon"><component :is="c.icon" /></el-icon>
              <span>{{ c.name }}</span>
            </el-menu-item>
          </el-sub-menu>
          <el-menu-item v-else :index="m.path">
            <el-icon v-if="m.icon"><component :is="m.icon" /></el-icon>
            <span>{{ m.name }}</span>
          </el-menu-item>
        </template>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header class="header">
        <div class="crumb">{{ route.meta?.title || '管理后台' }}</div>
        <div class="right">
          <el-button text @click="goFront">前台首页</el-button>
          <el-dropdown>
            <span class="user">
              <el-avatar :size="32" :src="user.userInfo?.avatar" />
              <span style="margin-left:8px;">{{ user.userInfo?.nickname || user.userInfo?.username }}</span>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item @click="router.push('/admin/profile')">个人信息</el-dropdown-item>
                <el-dropdown-item divided @click="logout">退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>
      <el-main class="main">
        <router-view />
      </el-main>
    </el-container>
    <PlayerBar />
  </el-container>
</template>

<style scoped>
.admin-layout { height: 100vh; }
.aside { background: #1f1f1f; color: #fff; }
.logo {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 0 18px;
  color: #fff;
  font-size: 16px;
  font-weight: 600;
  border-bottom: 1px solid #333;
  background: linear-gradient(135deg, #c20c0c 0%, #7a0808 100%);
}
.logo-icon {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: #fff;
  color: var(--primary);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  box-shadow: 0 2px 6px rgba(0,0,0,.3);
}
.logo-text { letter-spacing: 1px; }
.menu { border-right: none; }
.header {
  background: #fff;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  border-bottom: 1px solid #eee;
}
.crumb { font-size: 14px; color: #666; }
.right { display: flex; align-items: center; gap: 12px; }
.user { display: flex; align-items: center; cursor: pointer; }
.main { background: #f5f5f5; padding: 20px; padding-bottom: 84px; overflow: auto; }
</style>
