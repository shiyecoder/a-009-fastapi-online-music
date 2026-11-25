<script setup>
// 后台个人信息：修改资料 + 头像 + 密码（与前台 Me 相似）
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { apiMe, apiProfileUpdate, apiPasswordChange } from '../../api'
import { useUserStore } from '../../store/user'
import UploadImage from '../../components/UploadImage.vue'

const user = useUserStore()
const tab = ref('profile')
const profile = ref({})
const pwd = ref({ old_password: '', new_password: '', confirm: '' })

async function loadMe() {
  profile.value = (await apiMe()).data
  user.setUserInfo({ ...user.userInfo, ...profile.value })
}
async function saveProfile() {
  await apiProfileUpdate({
    nickname: profile.value.nickname, gender: profile.value.gender,
    birthday: profile.value.birthday, signature: profile.value.signature,
    phone: profile.value.phone, email: profile.value.email,
    avatar: profile.value.avatar
  })
  ElMessage.success('保存成功')
  await loadMe()
}
async function changePwd() {
  if (pwd.value.new_password !== pwd.value.confirm) return ElMessage.warning('两次密码不一致')
  if (!pwd.value.new_password) return ElMessage.warning('请输入新密码')
  await apiPasswordChange({ old_password: pwd.value.old_password, new_password: pwd.value.new_password })
  ElMessage.success('密码修改成功')
  pwd.value = { old_password: '', new_password: '', confirm: '' }
}
onMounted(loadMe)
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">个人信息</h2>
    <el-tabs v-model="tab">
      <el-tab-pane label="基本资料" name="profile">
        <el-form label-width="100px" style="max-width:560px;">
          <el-form-item label="头像">
            <UploadImage v-model="profile.avatar" type="avatar" width="100px" height="100px" />
          </el-form-item>
          <el-form-item label="账号"><el-input :model-value="profile.username" disabled /></el-form-item>
          <el-form-item label="昵称"><el-input v-model="profile.nickname" /></el-form-item>
          <el-form-item label="性别">
            <el-radio-group v-model="profile.gender">
              <el-radio value="男">男</el-radio><el-radio value="女">女</el-radio><el-radio value="未知">保密</el-radio>
            </el-radio-group>
          </el-form-item>
          <el-form-item label="生日"><el-input v-model="profile.birthday" /></el-form-item>
          <el-form-item label="手机"><el-input v-model="profile.phone" /></el-form-item>
          <el-form-item label="邮箱"><el-input v-model="profile.email" /></el-form-item>
          <el-form-item label="签名"><el-input v-model="profile.signature" type="textarea" /></el-form-item>
          <el-form-item><el-button type="primary" @click="saveProfile">保存</el-button></el-form-item>
        </el-form>
      </el-tab-pane>
      <el-tab-pane label="修改密码" name="pwd">
        <el-form label-width="110px" style="max-width:460px;">
          <el-form-item label="原密码"><el-input v-model="pwd.old_password" type="password" show-password /></el-form-item>
          <el-form-item label="新密码"><el-input v-model="pwd.new_password" type="password" show-password /></el-form-item>
          <el-form-item label="确认新密码"><el-input v-model="pwd.confirm" type="password" show-password /></el-form-item>
          <el-form-item><el-button type="primary" @click="changePwd">提交</el-button></el-form-item>
        </el-form>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>
