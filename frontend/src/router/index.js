// 路由
import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', redirect: '/home' },
  { path: '/login', component: () => import('../views/auth/Login.vue') },
  { path: '/register', component: () => import('../views/auth/Register.vue') },
  // 前台
  {
    path: '/',
    component: () => import('../layouts/FrontLayout.vue'),
    children: [
      { path: 'home', component: () => import('../views/front/Home.vue') },
      { path: 'songs', component: () => import('../views/front/Songs.vue') },
      { path: 'song/:id', component: () => import('../views/front/SongDetail.vue') },
      { path: 'playlists', component: () => import('../views/front/Playlists.vue') },
      { path: 'playlist/:id', component: () => import('../views/front/PlaylistDetail.vue') },
      { path: 'singers', component: () => import('../views/front/Singers.vue') },
      { path: 'singer/:id', component: () => import('../views/front/SingerDetail.vue') },
      { path: 'me', component: () => import('../views/front/Me.vue') }
    ]
  },
  // 后台
  {
    path: '/admin',
    component: () => import('../layouts/AdminLayout.vue'),
    children: [
      { path: '', redirect: '/admin/dashboard' },
      { path: 'dashboard', component: () => import('../views/admin/Dashboard.vue') },
      { path: 'user', component: () => import('../views/admin/User.vue') },
      { path: 'role', component: () => import('../views/admin/Role.vue') },
      { path: 'menu', component: () => import('../views/admin/Menu.vue') },
      { path: 'category', component: () => import('../views/admin/Category.vue') },
      { path: 'singer', component: () => import('../views/admin/Singer.vue') },
      { path: 'song', component: () => import('../views/admin/Song.vue') },
      { path: 'playlist', component: () => import('../views/admin/Playlist.vue') },
      { path: 'comment', component: () => import('../views/admin/Comment.vue') },
      { path: 'banner', component: () => import('../views/admin/Banner.vue') },
      { path: 'profile', component: () => import('../views/admin/Profile.vue') }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  let userInfo = null
  try { userInfo = JSON.parse(localStorage.getItem('userInfo') || 'null') } catch (e) {}
  // 后台必须登录
  if (to.path.startsWith('/admin')) {
    if (!token) return next('/login')
    const code = userInfo && userInfo.role_code
    if (code !== 'admin' && code !== 'manager') {
      // 普通用户禁止进入后台
      if (window.$message) window.$message.error('无权访问后台')
      return next('/home')
    }
  }
  // 个人中心必须登录
  if (to.path === '/me' && !token) {
    return next('/login')
  }
  next()
})

export default router
