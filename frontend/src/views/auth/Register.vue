<script setup>
// 注册页 — 与登录页同主题
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { apiRegister } from '../../api'

const router = useRouter()
const form = ref({ username: '', password: '', confirm: '', nickname: '' })
const loading = ref(false)

async function submit() {
  if (!form.value.username || !form.value.password) return ElMessage.warning('请填写账号密码')
  if (form.value.password !== form.value.confirm) return ElMessage.warning('两次密码不一致')
  if (form.value.password.length < 6) return ElMessage.warning('密码至少 6 位')
  loading.value = true
  try {
    await apiRegister({
      username: form.value.username,
      password: form.value.password,
      nickname: form.value.nickname || form.value.username
    })
    ElMessage.success('注册成功，请登录')
    router.push('/login')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="auth-page">
    <div class="bg" />
    <div class="mask" />

    <div class="brand">
      <div class="logo-row">
        <svg viewBox="0 0 64 64" width="44" height="44">
          <circle cx="32" cy="32" r="30" fill="#c20c0c" />
          <circle cx="32" cy="32" r="22" fill="none" stroke="#fff" stroke-width="1.2" opacity="0.5" />
          <circle cx="32" cy="32" r="14" fill="none" stroke="#fff" stroke-width="1.2" opacity="0.4" />
          <circle cx="32" cy="32" r="6" fill="#1f1f1f" />
          <circle cx="32" cy="32" r="2" fill="#c20c0c" />
        </svg>
        <div class="brand-name">MUSIC</div>
      </div>
      <h1 class="slogan">加入我们<br/>开启音乐之旅</h1>
      <p class="sub">免费注册 · 创建专属歌单<br/>探索属于自己的音乐世界</p>
      <div class="dots">
        <span class="dot" /><span class="dot active" /><span class="dot" />
      </div>
    </div>

    <div class="card-wrap">
      <div class="card">
        <div class="card-head">
          <div class="card-title">创建账号</div>
          <div class="card-sub">注册后即可享受全部功能</div>
        </div>
        <label class="lab">账号</label>
        <el-input v-model="form.username" placeholder="字母 / 数字组合" size="large" clearable />
        <label class="lab" style="margin-top:14px;">昵称</label>
        <el-input v-model="form.nickname" placeholder="选填，留空自动使用账号" size="large" clearable />
        <label class="lab" style="margin-top:14px;">密码</label>
        <el-input v-model="form.password" type="password" placeholder="至少 6 位" size="large" show-password />
        <label class="lab" style="margin-top:14px;">确认密码</label>
        <el-input v-model="form.confirm" type="password" placeholder="再次输入密码"
                  size="large" show-password @keyup.enter="submit" />
        <el-button type="danger" size="large" class="btn" :loading="loading" @click="submit">注 册</el-button>
        <div class="bottom">
          已有账号？<router-link to="/login" class="link strong">立即登录</router-link>
        </div>
      </div>
      <div class="copyright">© MUSIC · Listen. Feel. Discover.</div>
    </div>
  </div>
</template>

<style scoped>
.auth-page { position: fixed; inset: 0; display: flex; overflow: hidden;
  font-family: -apple-system, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif; }
.bg { position: absolute; inset: 0;
  background: url('/login-bg.jpg') center/cover no-repeat;
  filter: brightness(0.85); z-index: 0; }
.mask { position: absolute; inset: 0; z-index: 1;
  background:
    radial-gradient(ellipse at 30% 50%, rgba(194,12,12,0.18), transparent 60%),
    linear-gradient(120deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0.35) 50%, rgba(0,0,0,0.6) 100%); }
.brand { position: relative; z-index: 2; flex: 1;
  padding: 70px 80px; display: flex; flex-direction: column; color: #fff; }
.logo-row { display: flex; align-items: center; gap: 14px; }
.brand-name { font-size: 26px; font-weight: 700; letter-spacing: 4px; }
.slogan { margin-top: auto; font-size: 56px; font-weight: 700;
  line-height: 1.18; letter-spacing: 2px; text-shadow: 0 2px 14px rgba(0,0,0,0.35); }
.slogan::before { content: ''; display: block; width: 56px; height: 4px;
  background: #c20c0c; margin-bottom: 24px; border-radius: 2px; }
.sub { margin-top: 22px; font-size: 16px; line-height: 1.8;
  color: rgba(255,255,255,0.78); letter-spacing: 1px; }
.dots { margin-top: 44px; margin-bottom: 20px; display: flex; gap: 8px; }
.dot { width: 22px; height: 4px; border-radius: 2px; background: rgba(255,255,255,0.25); }
.dot.active { background: #c20c0c; width: 36px; }

.card-wrap { position: relative; z-index: 2; width: 480px;
  padding: 50px 60px; display: flex; flex-direction: column; justify-content: center;
  background: rgba(15, 15, 17, 0.72);
  backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
  border-left: 1px solid rgba(255,255,255,0.06); }
.card { color: #fff; }
.card-head { margin-bottom: 26px; }
.card-title { font-size: 30px; font-weight: 700; letter-spacing: 2px; }
.card-sub { margin-top: 8px; font-size: 13px; color: rgba(255,255,255,0.55); letter-spacing: 1px; }
.lab { display: block; font-size: 12px; color: rgba(255,255,255,0.7);
  margin-bottom: 6px; letter-spacing: 1px; }
.btn { width: 100%; margin-top: 24px; height: 46px; font-size: 16px; letter-spacing: 6px;
  background: linear-gradient(90deg, #c20c0c, #e02525); border: none; }
.btn:hover { background: linear-gradient(90deg, #e02525, #c20c0c); }
.bottom { margin-top: 18px; text-align: center; font-size: 13px; color: rgba(255,255,255,0.55); }
.link { color: rgba(255,255,255,0.6); cursor: pointer; }
.link.strong { color: #ff5252; font-weight: 600; margin-left: 4px; }
.copyright { margin-top: 30px; text-align: center; font-size: 11px;
  color: rgba(255,255,255,0.25); letter-spacing: 2px; }

:deep(.el-input__wrapper) {
  background: rgba(255,255,255,0.06) !important;
  box-shadow: 0 0 0 1px rgba(255,255,255,0.08) inset !important;
  border-radius: 6px; }
:deep(.el-input__wrapper:hover) { box-shadow: 0 0 0 1px rgba(194,12,12,0.6) inset !important; }
:deep(.el-input__wrapper.is-focus) { box-shadow: 0 0 0 1px #c20c0c inset !important; }
:deep(.el-input__inner) { color: #fff !important; }
:deep(.el-input__inner::placeholder) { color: rgba(255,255,255,0.35) !important; }

@media (max-width: 900px) {
  .brand { display: none; }
  .card-wrap { width: 100%; }
}
</style>
