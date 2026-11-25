<script setup>
// 歌单管理 + 歌单内歌曲管理
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiPlaylistPage, apiPlaylistSave, apiPlaylistDelete, apiPlaylistGet,
         apiSongPage, apiPlaylistSongAdd, apiPlaylistSongRemove } from '../../api'
import { formatDate } from '../../utils/format'
import UploadImage from '../../components/UploadImage.vue'

const list = ref([]); const total = ref(0); const page = ref(1); const pageSize = ref(10)
const keyword = ref('')
const dialog = ref(false); const form = ref({})
const songsDialog = ref(false); const cur = ref(null); const innerSongs = ref([])
const allSongs = ref([]); const addSongId = ref(0)

async function load() {
  const r = await apiPlaylistPage({ page: page.value, pageSize: pageSize.value, keyword: keyword.value })
  list.value = r.data.list; total.value = r.data.total
}
function add() { form.value = {}; dialog.value = true }
function edit(r) { form.value = { ...r }; dialog.value = true }
async function save() { await apiPlaylistSave(form.value); ElMessage.success('保存成功'); dialog.value = false; load() }
async function del(r) {
  await ElMessageBox.confirm(`删除歌单 ${r.name}？`, '提示', { type: 'warning' })
  await apiPlaylistDelete(r.id); ElMessage.success('删除成功'); load()
}
async function manageSongs(r) {
  cur.value = r
  const d = (await apiPlaylistGet(r.id)).data
  innerSongs.value = d.songs
  allSongs.value = (await apiSongPage({ page: 1, pageSize: 200 })).data.list
  songsDialog.value = true
}
async function addSong() {
  if (!addSongId.value) return
  await apiPlaylistSongAdd({ playlist_id: cur.value.id, song_id: addSongId.value })
  ElMessage.success('添加成功'); addSongId.value = 0
  innerSongs.value = (await apiPlaylistGet(cur.value.id)).data.songs
}
async function removeSong(s) {
  await apiPlaylistSongRemove(cur.value.id, s.id)
  ElMessage.success('已移除')
  innerSongs.value = (await apiPlaylistGet(cur.value.id)).data.songs
}
onMounted(load)
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">歌单管理</h2>
    <div class="search-bar">
      <el-input v-model="keyword" placeholder="歌单名称" clearable @keyup.enter="page=1;load()" />
      <el-button type="primary" @click="page=1;load()">搜索</el-button>
      <el-button type="success" @click="add">新增歌单</el-button>
    </div>
    <el-table :data="list">
      <el-table-column label="封面">
        <template #default="{ row }"><img v-if="row.cover" :src="row.cover" style="width:48px;height:48px;border-radius:4px;object-fit:cover;" /></template>
      </el-table-column>
      <el-table-column prop="name" label="歌单名" />
      <el-table-column prop="user_name" label="创建者" />
      <el-table-column prop="play_count" label="播放量" />
      <el-table-column prop="description" label="描述" show-overflow-tooltip />
      <el-table-column label="创建时间">
        <template #default="{ row }">{{ formatDate(row.create_time) }}</template>
      </el-table-column>
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="primary" link @click="edit(row)">编辑</el-button>
          <el-button type="warning" link @click="manageSongs(row)">歌曲</el-button>
          <el-button type="danger" link @click="del(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <div class="pagination-bar">
      <el-pagination background layout="total, prev, pager, next, jumper"
                     :total="total" v-model:current-page="page" :page-size="pageSize"
                     @current-change="load" />
    </div>

    <el-dialog v-model="dialog" :title="form.id ? '编辑歌单' : '新增歌单'" width="520px">
      <el-form label-width="80px">
        <el-form-item label="封面"><UploadImage v-model="form.cover" type="cover" /></el-form-item>
        <el-form-item label="名称"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="描述"><el-input v-model="form.description" type="textarea" :rows="3" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog=false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="songsDialog" title="管理歌单歌曲" width="640px">
      <div style="display:flex;gap:10px;margin-bottom:12px;">
        <el-select v-model="addSongId" filterable placeholder="选择歌曲" style="flex:1;">
          <el-option v-for="s in allSongs" :key="s.id" :label="`${s.name} - ${s.singer_name}`" :value="s.id" />
        </el-select>
        <el-button type="primary" @click="addSong">添加</el-button>
      </div>
      <el-table :data="innerSongs">
        <el-table-column prop="name" label="歌曲" />
        <el-table-column prop="singer_name" label="歌手" />
        <el-table-column label="操作">
          <template #default="{ row }">
            <el-button type="danger" link @click="removeSong(row)">移除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-dialog>
  </div>
</template>
