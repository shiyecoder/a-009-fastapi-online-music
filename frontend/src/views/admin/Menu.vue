<script setup>
// 菜单管理（隐藏入口，但路由仍可访问）
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiMenuList, apiMenuAll, apiMenuSave, apiMenuDelete } from '../../api'

const tree = ref([]); const all = ref([])
const dialog = ref(false); const form = ref({})

async function load() {
  tree.value = (await apiMenuList()).data
  all.value = (await apiMenuAll()).data
}
function add() { form.value = { parent_id: 0, sort: 0 }; dialog.value = true }
function edit(r) { form.value = { ...r }; dialog.value = true }
async function save() { await apiMenuSave(form.value); ElMessage.success('保存成功'); dialog.value = false; load() }
async function del(r) {
  await ElMessageBox.confirm(`删除菜单 ${r.name}？`, '提示', { type: 'warning' })
  await apiMenuDelete(r.id); ElMessage.success('删除成功'); load()
}
onMounted(load)
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">菜单管理</h2>
    <div class="search-bar"><el-button type="success" @click="add">新增菜单</el-button></div>
    <el-table :data="tree" row-key="id" default-expand-all
              :tree-props="{ children: 'children' }">
      <el-table-column prop="name" label="菜单名" />
      <el-table-column prop="path" label="路径" />
      <el-table-column prop="icon" label="图标" />
      <el-table-column prop="sort" label="排序" />
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="primary" link @click="edit(row)">编辑</el-button>
          <el-button type="danger" link @click="del(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialog" :title="form.id ? '编辑菜单' : '新增菜单'" width="460px">
      <el-form label-width="80px">
        <el-form-item label="父菜单">
          <el-select v-model="form.parent_id">
            <el-option label="顶级菜单" :value="0" />
            <el-option v-for="m in all" :key="m.id" :label="m.name" :value="m.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="菜单名"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="路径"><el-input v-model="form.path" /></el-form-item>
        <el-form-item label="图标"><el-input v-model="form.icon" placeholder="如 Setting" /></el-form-item>
        <el-form-item label="排序"><el-input-number v-model="form.sort" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog=false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>
