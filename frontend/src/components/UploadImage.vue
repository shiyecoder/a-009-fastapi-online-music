<script setup>
// 图片上传组件
import { ref, watch } from 'vue'
import { ElMessage } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'

const props = defineProps({
  modelValue: { type: String, default: '' },
  type: { type: String, default: 'cover' }, // avatar / cover / banner
  width: { type: String, default: '120px' },
  height: { type: String, default: '120px' }
})
const emit = defineEmits(['update:modelValue'])

const url = ref(props.modelValue)
watch(() => props.modelValue, v => (url.value = v))

const token = localStorage.getItem('token') || ''
const headers = { Authorization: `Bearer ${token}` }
const action = `/api/upload?type=${props.type}`

const beforeUpload = file => {
  if (file.size > 5 * 1024 * 1024) {
    ElMessage.warning('图片不能超过 5MB')
    return false
  }
}
const onSuccess = res => {
  if (res && res.code === 200) {
    url.value = res.data.url
    emit('update:modelValue', url.value)
    ElMessage.success('上传成功')
  } else {
    ElMessage.error(res.msg || '上传失败')
  }
}
</script>

<template>
  <el-upload
    :action="action"
    :headers="headers"
    :show-file-list="false"
    :before-upload="beforeUpload"
    :on-success="onSuccess"
    accept="image/*"
  >
    <div class="upload-box" :style="{ width, height }">
      <img v-if="url" :src="url" class="preview" />
      <el-icon v-else class="plus"><Plus /></el-icon>
    </div>
  </el-upload>
</template>

<style scoped>
.upload-box {
  border: 1px dashed #d9d9d9;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  overflow: hidden;
  background: #fafafa;
}
.upload-box:hover { border-color: var(--primary); }
.preview { width: 100%; height: 100%; object-fit: cover; }
.plus { font-size: 26px; color: #999; }
</style>
