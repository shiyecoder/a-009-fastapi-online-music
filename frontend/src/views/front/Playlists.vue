<script setup>
// 歌单列表页
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { apiPlaylistPage } from '../../api'

const router = useRouter()
const list = ref([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(12)
const keyword = ref('')

async function load() {
  const res = await apiPlaylistPage({ page: page.value, pageSize: pageSize.value, keyword: keyword.value })
  list.value = res.data.list
  total.value = res.data.total
}
function search() { page.value = 1; load() }
onMounted(load)
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">全部歌单</h2>
    <div class="search-bar">
      <el-input v-model="keyword" placeholder="搜索歌单名称" clearable @keyup.enter="search" />
      <el-button type="primary" @click="search">搜索</el-button>
    </div>
    <div class="grid">
      <div v-for="p in list" :key="p.id" class="item" @click="router.push(`/playlist/${p.id}`)">
        <div class="cover"><img :src="p.cover || '/default-cover.png'" /></div>
        <div class="name">{{ p.name }}</div>
        <div class="sub">▶ {{ p.play_count }} · {{ p.user_name }}</div>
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
.grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; }
.item { cursor: pointer; }
.cover { padding-top: 100%; position: relative; border-radius: 6px; overflow: hidden; background: #ddd; }
.cover img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.name { margin-top: 8px; font-size: 14px; }
.sub { font-size: 12px; color: #999; }
</style>
