<script setup>
// 角色管理 + 分配菜单
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiRolePage, apiRoleSave, apiRoleDelete, apiMenuAssignable, apiRoleMenus, apiRoleAssign } from '../../api'
import { formatDate } from '../../utils/format'

const list = ref([]); const total = ref(0); const page = ref(1); const pageSize = ref(10)
const keyword = ref('')
const dialog = ref(false); const form = ref({})
const assignDialog = ref(false); const assignRoleId = ref(0)
const menuTree = ref([]); const checkedMenus = ref([])
const treeRef = ref()

async function load() {
  const res = await apiRolePage({ page: page.value, pageSize: pageSize.value, keyword: keyword.value })
  list.value = res.data.list; total.value = res.data.total
}
function add() { form.value = {}; dialog.value = true }
function edit(r) { form.value = { ...r }; dialog.value = true }
async function save() {
  await apiRoleSave(form.value); ElMessage.success('保存成功'); dialog.value = false; load()
}
async function del(r) {
  await ElMessageBox.confirm(`删除角色 ${r.name}？`, '提示', { type: 'warning' })
  await apiRoleDelete(r.id); ElMessage.success('删除成功'); load()
}
async function openAssign(r) {
  assignRoleId.value = r.id
  menuTree.value = (await apiMenuAssignable()).data || []
  checkedMenus.value = (await apiRoleMenus(r.id)).data || []
  assignDialog.value = true
}
async function saveAssign() {
  // 仅取叶子节点 + 半选作为已分配（简化：取选中 + 半选）
  const checked = treeRef.value.getCheckedKeys()
  const half = treeRef.value.getHalfCheckedKeys()
  await apiRoleAssign({ role_id: assignRoleId.value, menu_ids: [...checked, ...half] })
  ElMessage.success('分配成功'); assignDialog.value = false
}
onMounted(load)
</script>

<template>
  <div class="page-card">
    <h2 class="page-title">角色管理</h2>
    <div class="search-bar">
      <el-input v-model="keyword" placeholder="角色名" clearable @keyup.enter="page=1;load()" />
      <el-button type="primary" @click="page=1;load()">搜索</el-button>
      <el-button type="success" @click="add">新增角色</el-button>
    </div>
    <el-table :data="list">
      <el-table-column prop="name" label="角色名" />
      <el-table-column prop="code" label="编码" />
      <el-table-column prop="remark" label="备注" />
      <el-table-column label="创建时间">
        <template #default="{ row }">{{ formatDate(row.create_time) }}</template>
      </el-table-column>
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="primary" link @click="edit(row)">编辑</el-button>
          <el-button type="warning" link @click="openAssign(row)">分配菜单</el-button>
          <el-button type="danger" link @click="del(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <div class="pagination-bar">
      <el-pagination background layout="total, prev, pager, next, jumper"
                     :total="total" v-model:current-page="page" :page-size="pageSize"
                     @current-change="load" />
    </div>

    <el-dialog v-model="dialog" :title="form.id ? '编辑角色' : '新增角色'" width="460px">
      <el-form label-width="80px">
        <el-form-item label="角色名"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="编码"><el-input v-model="form.code" /></el-form-item>
        <el-form-item label="备注"><el-input v-model="form.remark" type="textarea" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog=false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="assignDialog" title="分配菜单" width="480px">
      <el-tree ref="treeRef" :data="menuTree" show-checkbox node-key="id"
               :props="{ label: 'name', children: 'children' }"
               :default-checked-keys="checkedMenus" />
      <template #footer>
        <el-button @click="assignDialog=false">取消</el-button>
        <el-button type="primary" @click="saveAssign">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>
