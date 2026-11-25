// 全局播放器状态
import { defineStore } from 'pinia'
import { apiSongPlay } from '../api'

export const usePlayerStore = defineStore('player', {
  state: () => ({
    current: null,   // 当前歌曲
    list: [],        // 播放列表
    playing: false,
    // 自增令牌：每次调用 play() 自增，用于通知 PlayerBar 强制 reload
    // 解决"同一首歌再次点击播放"或"播放结束后重新点击播放"无响应问题
    playToken: 0
  }),
  actions: {
    play(song, list) {
      if (!song) return
      this.current = song
      if (list && list.length) this.list = list
      this.playing = true
      this.playToken++
      // 实时累加播放量并回写
      apiSongPlay(song.id).then(res => {
        const pc = res?.data?.play_count
        if (pc != null) {
          if (this.current && this.current.id === song.id) {
            this.current.play_count = pc
          }
          const item = this.list.find(s => s.id === song.id)
          if (item) item.play_count = pc
        }
      }).catch(() => {})
    },
    setPlaying(v) { this.playing = v },
    next() {
      if (!this.list.length || !this.current) return
      const idx = this.list.findIndex(s => s.id === this.current.id)
      const n = this.list[(idx + 1) % this.list.length]
      this.play(n, this.list)
    },
    prev() {
      if (!this.list.length || !this.current) return
      const idx = this.list.findIndex(s => s.id === this.current.id)
      const n = this.list[(idx - 1 + this.list.length) % this.list.length]
      this.play(n, this.list)
    }
  }
})
