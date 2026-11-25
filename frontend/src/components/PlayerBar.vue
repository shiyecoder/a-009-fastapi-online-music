<script setup>
// 全局底部播放器（前后台共用）
import { ref, computed, watch, onMounted, nextTick } from 'vue'
import { usePlayerStore } from '../store/player'
import { VideoPlay, VideoPause, DArrowLeft, DArrowRight, Headset } from '@element-plus/icons-vue'

const player = usePlayerStore()
const audio = ref(null)

// progress：跟随真实播放时间（仅由 timeupdate 写入）
const progress = ref(0)
// seekValue：slider 实际绑定值（拖动时与 progress 解耦）
const seekValue = ref(0)
const currentTime = ref(0)
const duration = ref(0)
const volume = ref(70)
const dragging = ref(false)   // 拖拽锁

const cover = computed(() => player.current?.cover || '')

// 真正去加载并播放当前歌曲
async function loadAndPlay() {
  await nextTick()
  const s = player.current
  if (!s || !audio.value) return
  // 切歌或重新播放：始终重置 src 并从头播放，保证 store.play() 第二次点击同一首也能响应
  if (audio.value.src !== s.url) {
    audio.value.src = s.url || ''
  }
  try {
    audio.value.currentTime = 0
  } catch (e) {}
  audio.value.load()
  if (player.playing) {
    try { await audio.value.play() } catch (e) {}
  }
}

// 监听 playToken：每次 store.play() 被调用都自增，强制 reload
// 即使是同一首歌（id 不变）或播放结束后再次点击播放也会触发
watch(
  () => player.playToken,
  () => loadAndPlay(),
  { immediate: true, flush: 'post' }
)

// 播放/暂停状态
watch(() => player.playing, p => {
  if (!audio.value) return
  if (p) audio.value.play().catch(() => {})
  else audio.value.pause()
})

// progress 变化时（非拖拽中）同步给 slider
watch(progress, v => {
  if (!dragging.value) seekValue.value = v
})

onMounted(() => {
  if (audio.value) audio.value.volume = volume.value / 100
  loadAndPlay()
})

function onTimeUpdate() {
  if (!audio.value) return
  currentTime.value = audio.value.currentTime
  duration.value = audio.value.duration || 0
  progress.value = duration.value ? (currentTime.value / duration.value) * 100 : 0
}
function onLoaded() {
  if (audio.value) duration.value = audio.value.duration || 0
}
// 拖拽过程中：锁住 progress -> seekValue 同步，仅更新显示时间
function onSeekInput(v) {
  dragging.value = true
  if (duration.value) currentTime.value = (v / 100) * duration.value
}
// 释放：真正 seek，等 audio 完成 seek 后再解锁
function onSeekChange(v) {
  if (audio.value && duration.value) {
    audio.value.currentTime = (v / 100) * duration.value
  }
}
function onSeeked() {
  // audio 真正跳转完成后再解锁，避免 progress 回弹
  progress.value = seekValue.value
  dragging.value = false
}
function changeVol(v) {
  volume.value = v
  if (audio.value) audio.value.volume = v / 100
}
function toggle() { player.setPlaying(!player.playing) }
function fmt(t) {
  if (!t || isNaN(t)) return '00:00'
  const m = Math.floor(t / 60), s = Math.floor(t % 60)
  return `${m < 10 ? '0' + m : m}:${s < 10 ? '0' + s : s}`
}
</script>

<template>
  <!-- 始终渲染 audio，避免首次播放因元素未挂载导致 src 不生效 -->
  <div class="player-bar" v-show="player.current">
    <audio
      ref="audio"
      @timeupdate="onTimeUpdate"
      @loadedmetadata="onLoaded"
      @seeked="onSeeked"
      @ended="player.next()"
    />
    <div class="left">
      <div class="cover-wrap">
        <img v-if="cover" :src="cover" class="cover" />
        <div v-else class="cover cover-placeholder">
          <el-icon><Headset /></el-icon>
        </div>
      </div>
      <div class="info">
        <div class="title">{{ player.current?.name }}</div>
        <div class="singer">{{ player.current?.singer_name }}</div>
      </div>
    </div>

    <div class="center">
      <div class="controls">
        <el-button :icon="DArrowLeft" circle @click="player.prev()" />
        <el-button class="play-btn" :icon="player.playing ? VideoPause : VideoPlay" circle @click="toggle" />
        <el-button :icon="DArrowRight" circle @click="player.next()" />
      </div>
      <div class="progress">
        <span class="time">{{ fmt(currentTime) }}</span>
        <el-slider
          v-model="seekValue"
          :show-tooltip="false"
          :min="0"
          :max="100"
          :step="0.1"
          @input="onSeekInput"
          @change="onSeekChange"
          class="progress-slider"
        />
        <span class="time">{{ fmt(duration) }}</span>
      </div>
    </div>

    <div class="right">
      <el-slider v-model="volume" :show-tooltip="false" @input="changeVol" class="vol-slider" />
    </div>
  </div>
</template>

<style scoped>
.player-bar {
  position: fixed;
  bottom: 0; left: 0; right: 0;
  height: 72px;
  background: linear-gradient(180deg, #2a2a2a 0%, #1a1a1a 100%);
  color: #eee;
  display: flex;
  align-items: center;
  padding: 0 24px;
  z-index: 9999;
  box-shadow: 0 -2px 10px rgba(0,0,0,.35);
  border-top: 1px solid #333;
}
.left { display: flex; align-items: center; width: 260px; flex-shrink: 0; }
.cover-wrap { width: 50px; height: 50px; }
.cover {
  width: 50px; height: 50px;
  border-radius: 6px;
  object-fit: cover;
  background: #444;
  display: block;
}
.cover-placeholder {
  display: flex; align-items: center; justify-content: center;
  background: linear-gradient(135deg, #c20c0c, #7a0808);
  color: #fff;
  font-size: 22px;
}
.info { margin-left: 12px; min-width: 0; flex: 1; }
.title {
  font-size: 14px; color: #fff;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.singer { font-size: 12px; color: #aaa; margin-top: 4px; }

.center {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  min-width: 0;
  padding: 0 16px;
}
.controls { display: flex; gap: 12px; align-items: center; margin-bottom: 4px; }
.controls .el-button {
  background: #3a3a3a !important;
  border-color: #3a3a3a !important;
  color: #fff !important;
}
.controls .el-button:hover {
  background: #4a4a4a !important;
  border-color: #4a4a4a !important;
  color: #fff !important;
}
.controls .play-btn,
.controls .play-btn:hover,
.controls .play-btn:focus {
  background: var(--primary) !important;
  border-color: var(--primary) !important;
  color: #fff !important;
  width: 40px; height: 40px;
}
.progress { display: flex; align-items: center; width: 100%; max-width: 640px; }
.time { font-size: 12px; color: #bbb; width: 44px; text-align: center; flex-shrink: 0; }
.progress-slider { flex: 1; margin: 0 12px; }

.right { width: 160px; flex-shrink: 0; display: flex; justify-content: flex-end; }
.vol-slider { width: 130px; }

/* slider 颜色：深色背景下需要更明显的对比 */
:deep(.el-slider__runway) { background-color: #555 !important; height: 4px; }
:deep(.el-slider__bar) { background-color: var(--primary) !important; height: 4px; }
:deep(.el-slider__button) {
  width: 14px; height: 14px;
  border: 2px solid var(--primary) !important;
  background: #fff !important;
}
:deep(.el-slider__button-wrapper) { z-index: 10; }
</style>
