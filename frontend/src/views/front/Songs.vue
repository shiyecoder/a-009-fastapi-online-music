<script setup>
// 歌曲列表页
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { apiSongPage, apiCategoryAll } from '../../api'
import { usePlayerStore } from '../../store/player'
import { VideoPlay } from '@element-plus/icons-vue'

const router = useRouter()
const player = usePlayerStore()
const list = ref([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(10)
const keyword = ref('')
const categoryId = ref(0)
const categories = ref([])

async function load() {
  const res = await apiSongPage({ page: page.value, pageSize: pageSize.value, keyword: keyword.value, category_id: categoryId.value })
  list.value = res.data.list
  total.value = res.data.total
}
function search() { page.value = 1; load() }
function play(s) { player.play(s, list.value) }

onMounted(async () => {
  categories.value = (await apiCategoryAll()).data
  load()
})
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">全部歌曲</h2>
    <div class="search-bar">
      <el-select v-model="categoryId" placeholder="分类" @change="search">
        <el-option label="全部分类" :value="0" />
        <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
      </el-select>
      <el-input v-model="keyword" placeholder="搜索歌曲名称" clearable @keyup.enter="search" />
      <el-button type="primary" @click="search">搜索</el-button>
    </div>
    <el-table :data="list">
      <el-table-column type="index" label="#" />
      <el-table-column prop="name" label="歌曲" />
      <el-table-column prop="singer_name" label="歌手" />
      <el-table-column prop="category_name" label="分类" />
      <el-table-column prop="duration" label="时长" />
      <el-table-column prop="play_count" label="播放量" />
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="primary" link :icon="VideoPlay" @click="play(row)">播放</el-button>
          <el-button link @click="router.push(`/song/${row.id}`)">详情</el-button>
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
