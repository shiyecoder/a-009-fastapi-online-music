<script setup>
// 歌手管理
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiSingerPage, apiSingerSave, apiSingerDelete } from '../../api'
import { formatDate } from '../../utils/format'
import UploadImage from '../../components/UploadImage.vue'

const list = ref([]); const total = ref(0); const page = ref(1); const pageSize = ref(10)
const keyword = ref('')
const dialog = ref(false); const form = ref({})

async function load() {
  const r = await apiSingerPage({ page: page.value, pageSize: pageSize.value, keyword: keyword.value })
  list.value = r.data.list; total.value = r.data.total
}
function add() { form.value = { gender: '男' }; dialog.value = true }
function edit(r) { form.value = { ...r }; dialog.value = true }
async function save() { await apiSingerSave(form.value); ElMessage.success('保存成功'); dialog.value = false; load() }
async function del(r) {
  await ElMessageBox.confirm(`删除歌手 ${r.name}？`, '提示', { type: 'warning' })
  await apiSingerDelete(r.id); ElMessage.success('删除成功'); load()
}
onMounted(load)
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">歌手管理</h2>
    <div class="search-bar">
      <el-input v-model="keyword" placeholder="歌手名" clearable @keyup.enter="page=1;load()" />
      <el-button type="primary" @click="page=1;load()">搜索</el-button>
      <el-button type="success" @click="add">新增歌手</el-button>
    </div>
    <el-table :data="list">
      <el-table-column label="头像">
        <template #default="{ row }"><el-avatar :size="40" :src="row.avatar" /></template>
      </el-table-column>
      <el-table-column prop="name" label="歌手名" />
      <el-table-column prop="gender" label="性别" />
      <el-table-column prop="region" label="地区" />
      <el-table-column prop="intro" label="简介" show-overflow-tooltip />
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

    <el-dialog v-model="dialog" :title="form.id ? '编辑歌手' : '新增歌手'" width="500px">
      <el-form label-width="80px">
        <el-form-item label="头像">
          <UploadImage v-model="form.avatar" type="avatar" />
        </el-form-item>
        <el-form-item label="名称"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="性别">
          <el-radio-group v-model="form.gender">
            <el-radio value="男">男</el-radio>
            <el-radio value="女">女</el-radio>
            <el-radio value="组合">组合</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="地区"><el-input v-model="form.region" /></el-form-item>
        <el-form-item label="简介"><el-input v-model="form.intro" type="textarea" :rows="3" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog=false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>
