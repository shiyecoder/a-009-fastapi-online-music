<script setup>
// 音频上传组件：上传成功后自动解析音频时长并通过事件回传
import { ref, watch } from 'vue'
import { ElMessage } from 'element-plus'
import { UploadFilled } from '@element-plus/icons-vue'

const props = defineProps({
  modelValue: { type: String, default: '' }
})
const emit = defineEmits(['update:modelValue', 'duration'])

const url = ref(props.modelValue)
watch(() => props.modelValue, v => (url.value = v))

const token = localStorage.getItem('token') || ''
const headers = { Authorization: `Bearer ${token}` }
const action = '/api/upload?type=audio'

function fmtDuration(sec) {
  if (!sec || isNaN(sec)) return ''
  const m = Math.floor(sec / 60)
  const s = Math.floor(sec % 60)
  return `${m < 10 ? '0' + m : m}:${s < 10 ? '0' + s : s}`
}

// 浏览器端解析音频 metadata 获取时长，无需后端配合
function readDuration(file) {
  return new Promise(resolve => {
    try {
      const objectUrl = URL.createObjectURL(file)
      const audio = document.createElement('audio')
      audio.preload = 'metadata'
      audio.onloadedmetadata = () => {
        const d = audio.duration
        URL.revokeObjectURL(objectUrl)
        resolve(d)
      }
      audio.onerror = () => {
        URL.revokeObjectURL(objectUrl)
        resolve(0)
      }
      audio.src = objectUrl
    } catch (e) {
      resolve(0)
    }
  })
}

const beforeUpload = file => {
  if (file.size > 50 * 1024 * 1024) {
    ElMessage.warning('音频不能超过 50MB')
    return false
  }
  // 异步解析时长（不阻塞上传），完成后通过事件抛出，新增/重新上传都会触发
  readDuration(file).then(sec => {
    if (sec) emit('duration', fmtDuration(sec))
  })
}
const onSuccess = res => {
  if (res && res.code === 200) {
    url.value = res.data.url
    emit('update:modelValue', url.value)
    ElMessage.success('音频上传成功')
  } else {
    ElMessage.error(res.msg || '上传失败')
  }
}
</script>

<template>
  <div>
    <el-upload
      :action="action"
      :headers="headers"
      :show-file-list="false"
      :before-upload="beforeUpload"
      :on-success="onSuccess"
      accept="audio/*"
    >
      <el-button type="primary" :icon="UploadFilled">点击上传音频</el-button>
    </el-upload>
    <div v-if="url" style="margin-top:8px;font-size:12px;color:#999;">已上传：{{ url }}</div>
  </div>
</template>
