<script setup>
// 歌手详情：展示歌手信息 + 作品
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { apiSingerGet, apiSongPage } from '../../api'
import { usePlayerStore } from '../../store/player'

const route = useRoute()
const player = usePlayerStore()
const singer = ref(null)
const songs = ref([])

async function load() {
  singer.value = (await apiSingerGet(route.params.id)).data
  const r = await apiSongPage({ page: 1, pageSize: 50, singer_id: route.params.id })
  songs.value = r.data.list
}
function play(s) { player.play(s, songs.value) }
watch(() => route.params.id, load)
onMounted(load)
</script>

<template>
  <div v-if="singer" class="page-card">
    <div class="head">
      <el-avatar :size="120" :src="singer.avatar" />
      <div class="info">
        <h1>{{ singer.name }}</h1>
        <div class="meta">{{ singer.gender }} · {{ singer.region }}</div>
        <p class="intro">{{ singer.intro }}</p>
      </div>
    </div>
    <h3>歌手作品 ({{ songs.length }})</h3>
    <el-table :data="songs">
      <el-table-column type="index" label="#" />
      <el-table-column prop="name" label="歌曲" />
      <el-table-column prop="category_name" label="分类" />
      <el-table-column prop="duration" label="时长" />
      <el-table-column prop="play_count" label="播放量" />
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="primary" link @click="play(row)">播放</el-button>
        </template>
      </el-table-column>
    </el-table>
  </div>
</template>

<style scoped>
.head { display: flex; gap: 24px; margin-bottom: 24px; }
.info h1 { margin: 0 0 8px 0; }
.meta { color: #999; }
.intro { line-height: 1.7; color: #555; margin-top: 12px; }
</style>
