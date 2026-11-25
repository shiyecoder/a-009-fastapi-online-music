<script setup>
// 歌曲管理
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiSongPage, apiSongSave, apiSongDelete, apiSingerAll, apiCategoryAll } from '../../api'
import { formatDate } from '../../utils/format'
import UploadImage from '../../components/UploadImage.vue'
import UploadAudio from '../../components/UploadAudio.vue'

const list = ref([]); const total = ref(0); const page = ref(1); const pageSize = ref(10)
const keyword = ref(''); const categoryId = ref(0); const singerId = ref(0)
const dialog = ref(false); const form = ref({})
const singers = ref([]); const categories = ref([])

async function load() {
  const r = await apiSongPage({ page: page.value, pageSize: pageSize.value, keyword: keyword.value,
                                category_id: categoryId.value, singer_id: singerId.value })
  list.value = r.data.list; total.value = r.data.total
}
function add() { form.value = {}; dialog.value = true }
function edit(r) { form.value = { ...r }; dialog.value = true }
async function save() { await apiSongSave(form.value); ElMessage.success('保存成功'); dialog.value = false; load() }
async function del(r) {
  await ElMessageBox.confirm(`删除歌曲 ${r.name}？`, '提示', { type: 'warning' })
  await apiSongDelete(r.id); ElMessage.success('删除成功'); load()
}
onMounted(async () => {
  singers.value = (await apiSingerAll()).data
  categories.value = (await apiCategoryAll()).data
  load()
})
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">歌曲管理</h2>
    <div class="search-bar">
      <el-select v-model="categoryId" @change="page=1;load()">
        <el-option label="全部分类" :value="0" />
        <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
      </el-select>
      <el-select v-model="singerId" @change="page=1;load()">
        <el-option label="全部歌手" :value="0" />
        <el-option v-for="s in singers" :key="s.id" :label="s.name" :value="s.id" />
      </el-select>
      <el-input v-model="keyword" placeholder="歌曲名" clearable @keyup.enter="page=1;load()" />
      <el-button type="primary" @click="page=1;load()">搜索</el-button>
      <el-button type="success" @click="add">新增歌曲</el-button>
    </div>
    <el-table :data="list">
      <el-table-column label="封面">
        <template #default="{ row }"><img :src="row.cover" v-if="row.cover" style="width:40px;height:40px;border-radius:4px;object-fit:cover;" /></template>
      </el-table-column>
      <el-table-column prop="name" label="歌曲名" />
      <el-table-column prop="singer_name" label="歌手" />
      <el-table-column prop="category_name" label="分类" />
      <el-table-column prop="duration" label="时长" />
      <el-table-column prop="play_count" label="播放量" />
      <el-table-column label="创建时间">
        <template #default="{ row }">{{ formatDate(row.create_time) }}</template>
      </el-table-column>
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="primary" link @click="edit(row)">编辑</el-button>
          <el-button type="danger" link @click="del(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <div class="pagination-bar">
      <el-pagination background layout="total, prev, pager, next, jumper"
                     :total="total" v-model:current-page="page" :page-size="pageSize"
                     @current-change="load" />
    </div>

    <el-dialog v-model="dialog" :title="form.id ? '编辑歌曲' : '新增歌曲'" width="600px">
      <el-form label-width="90px">
        <el-form-item label="封面">
          <UploadImage v-model="form.cover" type="cover" />
        </el-form-item>
        <el-form-item label="名称"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="歌手">
          <el-select v-model="form.singer_id" filterable>
            <el-option v-for="s in singers" :key="s.id" :label="s.name" :value="s.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="分类">
          <el-select v-model="form.category_id">
            <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="时长"><el-input v-model="form.duration" placeholder="如 03:45" /></el-form-item>
        <el-form-item label="音频文件">
          <UploadAudio v-model="form.url" @duration="d => form.duration = d" />
        </el-form-item>
        <el-form-item label="歌词"><el-input v-model="form.lyric" type="textarea" :rows="4" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog=false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>
