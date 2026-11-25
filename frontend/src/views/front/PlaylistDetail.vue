<script setup>
// 歌单详情
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { apiPlaylistGet } from '../../api'
import { usePlayerStore } from '../../store/player'
import { VideoPlay } from '@element-plus/icons-vue'

const route = useRoute()
const player = usePlayerStore()
const data = ref(null)

async function load() {
  const res = await apiPlaylistGet(route.params.id)
  data.value = res.data
}
function play(s) { player.play(s, data.value.songs) }
function playAll() {
  if (data.value?.songs?.length) player.play(data.value.songs[0], data.value.songs)
}
watch(() => route.params.id, load)
onMounted(load)
</script>

<template>
  <div v-if="data" class="page-card">
    <div class="head">
      <img :src="data.cover || '/default-cover.png'" class="cover" />
      <div class="info">
        <h1>{{ data.name }}</h1>
        <p class="desc">{{ data.description }}</p>
        <div class="meta">播放量：{{ data.play_count }} · 歌曲数：{{ data.songs.length }}</div>
        <el-button type="primary" @click="playAll">▶ 播放全部</el-button>
      </div>
    </div>
    <el-table :data="data.songs">
      <el-table-column type="index" label="#" />
      <el-table-column prop="name" label="歌曲" />
      <el-table-column prop="singer_name" label="歌手" />
      <el-table-column prop="category_name" label="分类" />
      <el-table-column prop="duration" label="时长" />
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="primary" link :icon="VideoPlay" @click="play(row)">播放</el-button>
        </template>
      </el-table-column>
    </el-table>
  </div>
</template>

<style scoped>
.head { display: flex; gap: 24px; margin-bottom: 20px; }
.cover { width: 200px; height: 200px; border-radius: 8px; background: #ddd; object-fit: cover; }
.info h1 { margin: 0 0 10px 0; }
.desc { color: #666; line-height: 1.6; }
.meta { color: #999; margin: 10px 0; font-size: 13px; }
</style>
