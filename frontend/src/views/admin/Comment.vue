<script setup>
// 评论管理
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiCommentPage, apiCommentDelete } from '../../api'
import { formatDate } from '../../utils/format'

const list = ref([]); const total = ref(0); const page = ref(1); const pageSize = ref(10)
const keyword = ref('')

async function load() {
  const r = await apiCommentPage({ page: page.value, pageSize: pageSize.value, keyword: keyword.value })
  list.value = r.data.list; total.value = r.data.total
}
async function del(r) {
  await ElMessageBox.confirm('确认删除该评论？', '提示', { type: 'warning' })
  await apiCommentDelete(r.id); ElMessage.success('删除成功'); load()
}
onMounted(load)
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">评论管理</h2>
    <div class="search-bar">
      <el-input v-model="keyword" placeholder="评论关键词" clearable @keyup.enter="page=1;load()" />
      <el-button type="primary" @click="page=1;load()">搜索</el-button>
    </div>
    <el-table :data="list">
      <el-table-column prop="user_name" label="用户" />
      <el-table-column prop="song_name" label="歌曲" />
      <el-table-column prop="content" label="内容" show-overflow-tooltip />
      <el-table-column prop="like_count" label="点赞" />
      <el-table-column label="评论时间">
        <template #default="{ row }">{{ formatDate(row.create_time) }}</template>
      </el-table-column>
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="danger" link @click="del(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <div class="pagination-bar">
      <el-pagination background layout="total, prev, pager, next, jumper"
                     :total="total" v-model:current-page="page" :page-size="pageSize"
                     @current-change="load" />
    </div>
  </div>
</template>
