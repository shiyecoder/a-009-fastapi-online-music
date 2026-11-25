<script setup>
// 用户管理
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiUserPage, apiUserSave, apiUserDelete, apiRoleAll } from '../../api'
import { formatDate } from '../../utils/format'
import UploadImage from '../../components/UploadImage.vue'

const list = ref([]); const total = ref(0)
const page = ref(1); const pageSize = ref(10)
const keyword = ref('')
const dialogVisible = ref(false)
const form = ref({})
const roles = ref([])

async function load() {
  const res = await apiUserPage({ page: page.value, pageSize: pageSize.value, keyword: keyword.value })
  list.value = res.data.list; total.value = res.data.total
}
function search() { page.value = 1; load() }
function add() { form.value = { gender: '未知', role_id: 3, status: 1 }; dialogVisible.value = true }
function edit(r) { form.value = { ...r, password: '' }; dialogVisible.value = true }
async function del(r) {
  await ElMessageBox.confirm(`确认删除用户 ${r.username}？`, '提示', { type: 'warning' })
  await apiUserDelete(r.id); ElMessage.success('删除成功'); load()
}
async function save() {
  await apiUserSave(form.value); ElMessage.success('保存成功')
  dialogVisible.value = false; load()
}
onMounted(async () => {
  roles.value = (await apiRoleAll()).data
  load()
})
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">用户管理</h2>
    <div class="search-bar">
      <el-input v-model="keyword" placeholder="账号 / 昵称" clearable @keyup.enter="search" />
      <el-button type="primary" @click="search">搜索</el-button>
      <el-button type="success" @click="add">新增用户</el-button>
    </div>
    <el-table :data="list">
      <el-table-column label="头像">
        <template #default="{ row }"><el-avatar :size="32" :src="row.avatar" /></template>
      </el-table-column>
      <el-table-column prop="username" label="账号" />
      <el-table-column prop="nickname" label="昵称" />
      <el-table-column prop="gender" label="性别" />
      <el-table-column prop="phone" label="手机" />
      <el-table-column prop="email" label="邮箱" />
      <el-table-column prop="role_name" label="角色" />
      <el-table-column label="状态">
        <template #default="{ row }">
          <el-tag :type="row.status === 1 ? 'success' : 'danger'" size="small">
            {{ row.status === 1 ? '启用' : '禁用' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="创建时间">
        <template #default="{ row }">{{ formatDate(row.create_time) }}</template>
      </el-table-column>
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="primary" link @click="edit(row)">编辑</el-button>
          <el-button type="danger" link @click="del(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <div class="pagination-bar">
      <el-pagination background layout="total, prev, pager, next, jumper"
                     :total="total" v-model:current-page="page" :page-size="pageSize"
                     @current-change="load" />
    </div>

    <el-dialog v-model="dialogVisible" :title="form.id ? '编辑用户' : '新增用户'" width="560px">
      <el-form label-width="90px">
        <el-form-item label="头像">
          <UploadImage v-model="form.avatar" type="avatar" width="90px" height="90px" />
        </el-form-item>
        <el-form-item label="账号"><el-input v-model="form.username" :disabled="!!form.id" /></el-form-item>
        <el-form-item label="密码"><el-input v-model="form.password" type="password"
                                            :placeholder="form.id ? '不修改请留空' : ''" /></el-form-item>
        <el-form-item label="昵称"><el-input v-model="form.nickname" /></el-form-item>
        <el-form-item label="角色">
          <el-select v-model="form.role_id">
            <el-option v-for="r in roles" :key="r.id" :label="r.name" :value="r.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="性别">
          <el-radio-group v-model="form.gender">
            <el-radio value="男">男</el-radio>
            <el-radio value="女">女</el-radio>
            <el-radio value="未知">未知</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="手机"><el-input v-model="form.phone" /></el-form-item>
        <el-form-item label="邮箱"><el-input v-model="form.email" /></el-form-item>
        <el-form-item label="状态">
          <el-radio-group v-model="form.status">
            <el-radio :value="1">启用</el-radio>
            <el-radio :value="0">禁用</el-radio>
          </el-radio-group>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>
