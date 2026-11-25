<script setup>
// 轮播图管理
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiBannerPage, apiBannerSave, apiBannerDelete } from '../../api'
import { formatDate } from '../../utils/format'
import UploadImage from '../../components/UploadImage.vue'

const list = ref([]); const total = ref(0); const page = ref(1); const pageSize = ref(10)
const keyword = ref('')
const dialog = ref(false); const form = ref({})

async function load() {
  const r = await apiBannerPage({ page: page.value, pageSize: pageSize.value, keyword: keyword.value })
  list.value = r.data.list; total.value = r.data.total
}
function add() { form.value = { sort: 0 }; dialog.value = true }
function edit(r) { form.value = { ...r }; dialog.value = true }
async function save() {
  if (!form.value.image) return ElMessage.warning('请上传图片')
  await apiBannerSave(form.value); ElMessage.success('保存成功'); dialog.value = false; load()
}
async function del(r) {
  await ElMessageBox.confirm('确认删除？', '提示', { type: 'warning' })
  await apiBannerDelete(r.id); ElMessage.success('删除成功'); load()
}
onMounted(load)
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">轮播图管理</h2>
    <div class="search-bar">
      <el-input v-model="keyword" placeholder="标题" clearable @keyup.enter="page=1;load()" />
      <el-button type="primary" @click="page=1;load()">搜索</el-button>
      <el-button type="success" @click="add">新增轮播</el-button>
    </div>
    <el-table :data="list">
      <el-table-column label="图片">
        <template #default="{ row }"><img :src="row.image" style="width:120px;height:50px;object-fit:cover;border-radius:4px;" /></template>
      </el-table-column>
      <el-table-column prop="title" label="标题" />
      <el-table-column prop="link" label="跳转链接" />
      <el-table-column prop="sort" label="排序" />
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

    <el-dialog v-model="dialog" :title="form.id ? '编辑' : '新增'" width="500px">
      <el-form label-width="80px">
        <el-form-item label="图片">
          <UploadImage v-model="form.image" type="banner" width="240px" height="100px" />
        </el-form-item>
        <el-form-item label="标题"><el-input v-model="form.title" /></el-form-item>
        <el-form-item label="跳转链接"><el-input v-model="form.link" placeholder="如 /playlist/1" /></el-form-item>
        <el-form-item label="排序"><el-input-number v-model="form.sort" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog=false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>
