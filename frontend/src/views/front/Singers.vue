<script setup>
// 歌手列表
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { apiSingerPage } from '../../api'

const router = useRouter()
const list = ref([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(12)
const keyword = ref('')

async function load() {
  const res = await apiSingerPage({ page: page.value, pageSize: pageSize.value, keyword: keyword.value })
  list.value = res.data.list; total.value = res.data.total
}
function search() { page.value = 1; load() }
onMounted(load)
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">入驻歌手</h2>
    <div class="search-bar">
      <el-input v-model="keyword" placeholder="搜索歌手" clearable @keyup.enter="search" />
      <el-button type="primary" @click="search">搜索</el-button>
    </div>
    <div class="grid">
      <div v-for="s in list" :key="s.id" class="item" @click="router.push(`/singer/${s.id}`)">
        <el-avatar :size="80" :src="s.avatar" />
        <div class="n">{{ s.name }}</div>
        <div class="r">{{ s.region }}</div>
      </div>
    </div>
    <div class="pagination-bar">
      <el-pagination background layout="total, prev, pager, next, jumper"
                     :total="total" v-model:current-page="page" :page-size="pageSize"
                     @current-change="load" />
    </div>
  </div>
</template>

<style scoped>
.grid { display: grid; grid-template-columns: repeat(6, 1fr); gap: 18px; text-align: center; }
.item { cursor: pointer; padding: 14px 0; }
.n { margin-top: 10px; font-size: 14px; }
.r { font-size: 12px; color: #999; }
</style>
