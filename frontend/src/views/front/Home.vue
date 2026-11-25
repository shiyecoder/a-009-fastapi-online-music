<script setup>
// 首页：参考网易云首页布局
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { apiBannerList, apiSongHot, apiSongNew, apiPlaylistPage, apiSingerAll } from '../../api'
import { usePlayerStore } from '../../store/player'
import { VideoPlay } from '@element-plus/icons-vue'

const router = useRouter()
const player = usePlayerStore()

const banners = ref([])
const hotSongs = ref([])
const newSongs = ref([])
const playlists = ref([])
const singers = ref([])

async function load() {
  banners.value = (await apiBannerList()).data || []
  hotSongs.value = (await apiSongHot(8)).data || []
  newSongs.value = (await apiSongNew(8)).data || []
  playlists.value = ((await apiPlaylistPage({ page: 1, pageSize: 8 })).data.list) || []
  singers.value = ((await apiSingerAll()).data || []).slice(0, 6)
}

function play(s) {
  player.play(s, hotSongs.value)
}

onMounted(load)
</script>

<template>
  <div class="home">
    <!-- 轮播 -->
    <el-carousel v-if="banners.length" :interval="4000" height="280px" indicator-position="outside">
      <el-carousel-item v-for="b in banners" :key="b.id">
        <div class="banner" :style="{ backgroundImage: `url(${b.image})` }">
          <div class="banner-mask">
            <div class="banner-title">{{ b.title }}</div>
          </div>
        </div>
      </el-carousel-item>
    </el-carousel>

    <!-- 推荐歌单 -->
    <section class="section">
      <h2 class="sec-title"><span class="dot"></span>推荐歌单
        <el-link @click="router.push('/playlists')" class="more">更多 →</el-link>
      </h2>
      <div class="grid grid-4">
        <div v-for="p in playlists" :key="p.id" class="card-item" @click="router.push(`/playlist/${p.id}`)">
          <div class="cover-wrap">
            <img :src="p.cover || '/default-cover.png'" />
            <div class="play-count">▶ {{ p.play_count || 0 }}</div>
          </div>
          <div class="name">{{ p.name }}</div>
        </div>
      </div>
    </section>

    <!-- 热门歌曲 -->
    <section class="section">
      <h2 class="sec-title"><span class="dot"></span>热门推荐
        <el-link @click="router.push('/songs')" class="more">更多 →</el-link>
      </h2>
      <div class="grid grid-2">
        <div v-for="(s, i) in hotSongs" :key="s.id" class="song-row" @click="play(s)">
          <div class="rank">{{ i + 1 }}</div>
          <img :src="s.cover || '/default-cover.png'" class="cover-sm" />
          <div class="info">
            <div class="title">{{ s.name }}</div>
            <div class="sub">{{ s.singer_name }}</div>
          </div>
          <el-icon class="play-btn"><VideoPlay /></el-icon>
        </div>
      </div>
    </section>

    <!-- 新歌 -->
    <section class="section">
      <h2 class="sec-title"><span class="dot"></span>新歌速递</h2>
      <div class="grid grid-4">
        <div v-for="s in newSongs" :key="s.id" class="card-item" @click="router.push(`/song/${s.id}`)">
          <div class="cover-wrap">
            <img :src="s.cover || '/default-cover.png'" />
          </div>
          <div class="name">{{ s.name }}</div>
          <div class="singer">{{ s.singer_name }}</div>
        </div>
      </div>
    </section>

    <!-- 入驻歌手 -->
    <section class="section">
      <h2 class="sec-title"><span class="dot"></span>入驻歌手
        <el-link @click="router.push('/singers')" class="more">更多 →</el-link>
      </h2>
      <div class="singer-grid">
        <div v-for="s in singers" :key="s.id" class="singer-item" @click="router.push(`/singer/${s.id}`)">
          <el-avatar :size="60" :src="s.avatar" />
          <div class="sn">{{ s.name }}</div>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.home { padding-bottom: 30px; }
.banner {
  width: 100%; height: 100%;
  background-size: cover; background-position: center;
  display: flex; align-items: flex-end;
  border-radius: 8px;
  background-color: #555;
}
.banner-mask {
  width: 100%;
  background: linear-gradient(to top, rgba(0,0,0,.5), transparent);
  padding: 16px;
  border-radius: 0 0 8px 8px;
}
.banner-title { color: #fff; font-size: 22px; font-weight: 600; }

.section { margin-top: 30px; }
.sec-title {
  font-size: 18px; font-weight: 600; margin: 0 0 16px 0;
  display: flex; align-items: center;
}
.sec-title .dot {
  width: 18px; height: 18px; border-radius: 50%; background: var(--primary);
  display: inline-block; margin-right: 8px;
}
.more { margin-left: auto; font-size: 13px; }

.grid { display: grid; gap: 16px; }
.grid-4 { grid-template-columns: repeat(4, 1fr); }
.grid-2 { grid-template-columns: repeat(2, 1fr); }

.card-item { cursor: pointer; }
.cover-wrap { position: relative; padding-top: 100%; border-radius: 6px; overflow: hidden; background: #ddd; }
.cover-wrap img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.play-count { position: absolute; right: 6px; top: 6px; color: #fff; font-size: 12px; background: rgba(0,0,0,.4); padding: 2px 8px; border-radius: 10px; }
.name { font-size: 14px; margin-top: 8px; line-height: 1.3; color: #333; }
.singer { font-size: 12px; color: #999; }

.song-row {
  display: flex; align-items: center;
  background: #fff; padding: 8px 12px; border-radius: 6px; cursor: pointer;
  transition: background .2s;
}
.song-row:hover { background: #fafafa; }
.song-row .rank { width: 28px; color: #999; font-size: 18px; font-weight: 600; }
.cover-sm { width: 48px; height: 48px; border-radius: 4px; object-fit: cover; background: #ddd; }
.song-row .info { flex: 1; margin-left: 10px; min-width: 0; }
.song-row .title { font-size: 14px; color: #333; }
.song-row .sub { font-size: 12px; color: #999; margin-top: 2px; }
.play-btn { font-size: 22px; color: var(--primary); }

.singer-grid { display: grid; grid-template-columns: repeat(6, 1fr); gap: 16px; text-align: center; }
.singer-item { cursor: pointer; }
.sn { margin-top: 8px; font-size: 13px; }
</style>
