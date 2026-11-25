<script setup>
// 歌曲详情 + 评论
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { apiSongGet, apiCommentPage, apiCommentAdd, apiCommentLike, apiCollectToggle, apiCollectCheck } from '../../api'
import { usePlayerStore } from '../../store/player'
import { useUserStore } from '../../store/user'
import { ElMessage } from 'element-plus'
import { formatDate } from '../../utils/format'

const route = useRoute()
const player = usePlayerStore()
const user = useUserStore()

const song = ref(null)
const comments = ref([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(10)
const newComment = ref('')
const collected = ref(false)

async function load() {
  const res = await apiSongGet(route.params.id)
  song.value = res.data
  const c = await apiCommentPage({ page: page.value, pageSize: pageSize.value, song_id: route.params.id })
  comments.value = c.data.list
  total.value = c.data.total
  if (user.token) {
    try { collected.value = (await apiCollectCheck(route.params.id)).data.collected } catch (e) {}
  }
}
function play() { player.play(song.value, [song.value]) }
async function submitComment() {
  if (!user.token) return ElMessage.warning('请先登录')
  if (!newComment.value.trim()) return
  await apiCommentAdd({ song_id: Number(route.params.id), content: newComment.value })
  ElMessage.success('评论成功')
  newComment.value = ''
  load()
}
async function like(c) {
  if (!user.token) return ElMessage.warning('请先登录')
  const res = await apiCommentLike(c.id)
  // 后端返回最新点赞数；同时同步到当前列表项，触发视图更新
  const pc = res?.data?.like_count
  if (pc != null) c.like_count = pc
  if (res?.data && 'liked' in res.data) c.liked = res.data.liked
  ElMessage.success(res?.msg || '操作成功')
}
async function toggleCollect() {
  if (!user.token) return ElMessage.warning('请先登录')
  const res = await apiCollectToggle(route.params.id)
  collected.value = res.data.collected
}

watch(() => route.params.id, load)
onMounted(load)
</script>

<template>
  <div v-if="song" class="page-card">
    <div class="head">
      <img :src="song.cover || '/default-cover.png'" class="cover" />
      <div class="info">
        <h1 class="title">{{ song.name }}</h1>
        <div class="meta">歌手：{{ song.singer_name }} · 分类：{{ song.category_name }} · 时长：{{ song.duration }}</div>
        <div class="meta">播放量：{{ song.play_count }}</div>
        <div class="actions">
          <el-button type="primary" @click="play">▶ 播放</el-button>
          <el-button :type="collected ? 'danger' : 'default'" @click="toggleCollect">
            {{ collected ? '已收藏' : '收藏' }}
          </el-button>
        </div>
      </div>
    </div>
    <div class="lyric">
      <h3>歌词</h3>
      <pre>{{ song.lyric || '暂无歌词' }}</pre>
    </div>
    <div class="comments">
      <h3>评论 ({{ total }})</h3>
      <div class="add-comment">
        <el-input v-model="newComment" type="textarea" :rows="3" placeholder="说点什么吧..." />
        <el-button type="primary" @click="submitComment" style="margin-top:8px;">发表评论</el-button>
      </div>
      <div v-for="c in comments" :key="c.id" class="comment-item">
        <el-avatar :size="36" :src="c.avatar" />
        <div class="c-content">
          <div><b>{{ c.user_name }}</b> <span class="t">{{ formatDate(c.create_time) }}</span></div>
          <div class="text">{{ c.content }}</div>
          <div class="ops">
            <el-link @click="like(c)">👍 {{ c.like_count || 0 }}</el-link>
          </div>
        </div>
      </div>
      <div class="pagination-bar">
        <el-pagination background layout="prev, pager, next" :total="total"
                       v-model:current-page="page" :page-size="pageSize" @current-change="load" />
      </div>
    </div>
  </div>
</template>

<style scoped>
.head { display: flex; gap: 24px; margin-bottom: 24px; }
.cover { width: 200px; height: 200px; border-radius: 8px; object-fit: cover; background: #ddd; }
.title { margin: 0 0 12px 0; font-size: 24px; }
.meta { color: #666; font-size: 13px; margin-bottom: 6px; }
.actions { margin-top: 16px; }
.lyric { background: #f9f9f9; padding: 16px; border-radius: 6px; margin-bottom: 24px; }
.lyric pre { font-family: inherit; white-space: pre-wrap; color: #555; line-height: 1.8; }
.comments h3 { font-size: 16px; }
.comment-item { display: flex; gap: 12px; padding: 12px 0; border-bottom: 1px solid #eee; }
.c-content { flex: 1; font-size: 13px; }
.t { color: #aaa; font-size: 12px; margin-left: 6px; }
.text { margin: 6px 0; color: #333; }
.ops { color: #999; }
</style>
