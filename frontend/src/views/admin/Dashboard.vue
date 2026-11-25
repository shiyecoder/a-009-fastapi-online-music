<script setup>
// 后台首页：5-7 个图表 + 卡片，单屏显示
import { ref, onMounted, nextTick } from 'vue'
import * as echarts from 'echarts'
import { apiStatsOverview } from '../../api'

const stat = ref({ card: {}, gender: [], category: [], userTrend: [], commentTrend: [], singerTop: [], hotSongs: [] })
const charts = {}

function makeChart(id, opt) {
  const el = document.getElementById(id); if (!el) return
  const c = echarts.init(el)
  c.setOption(opt)
  charts[id] = c
}

async function load() {
  const res = await apiStatsOverview()
  stat.value = res.data
  await nextTick()

  // 1. 性别饼图
  makeChart('chart-gender', {
    tooltip: { trigger: 'item' },
    color: ['#c20c0c', '#1f1f1f', '#888'],
    series: [{
      type: 'pie', radius: ['45%', '70%'],
      data: stat.value.gender,
      label: { fontSize: 11 }
    }]
  })

  // 2. 分类柱状
  makeChart('chart-category', {
    tooltip: {},
    grid: { left: 30, right: 20, top: 20, bottom: 24 },
    xAxis: { type: 'category', data: stat.value.category.map(i => i.name), axisLabel: { fontSize: 10 } },
    yAxis: { type: 'value' },
    series: [{ type: 'bar', data: stat.value.category.map(i => i.value), itemStyle: { color: '#c20c0c' }, barMaxWidth: 24 }]
  })

  // 3. 用户折线
  makeChart('chart-user', {
    tooltip: { trigger: 'axis' },
    grid: { left: 30, right: 20, top: 20, bottom: 24 },
    xAxis: { type: 'category', data: stat.value.userTrend.map(i => i.date), axisLabel: { fontSize: 10 } },
    yAxis: { type: 'value' },
    series: [{ type: 'line', smooth: true, data: stat.value.userTrend.map(i => i.value),
               itemStyle: { color: '#c20c0c' }, areaStyle: { color: 'rgba(194,12,12,0.15)' } }]
  })

  // 4. 评论折线
  makeChart('chart-comment', {
    tooltip: { trigger: 'axis' },
    grid: { left: 30, right: 20, top: 20, bottom: 24 },
    xAxis: { type: 'category', data: stat.value.commentTrend.map(i => i.date), axisLabel: { fontSize: 10 } },
    yAxis: { type: 'value' },
    series: [{ type: 'line', smooth: true, data: stat.value.commentTrend.map(i => i.value),
               itemStyle: { color: '#1f1f1f' }, areaStyle: { color: 'rgba(31,31,31,0.1)' } }]
  })

  // 5. 歌手 Top10
  makeChart('chart-singer', {
    tooltip: {},
    grid: { left: 70, right: 20, top: 10, bottom: 24 },
    xAxis: { type: 'value' },
    yAxis: { type: 'category', data: stat.value.singerTop.map(i => i.name).reverse(), axisLabel: { fontSize: 11 } },
    series: [{ type: 'bar', data: stat.value.singerTop.map(i => i.value).reverse(),
               itemStyle: { color: '#c20c0c' }, barMaxWidth: 14 }]
  })

  window.addEventListener('resize', resize)
}

function resize() { Object.values(charts).forEach(c => c.resize()) }

onMounted(load)
</script>

<template>
  <div class="dashboard">
    <!-- 卡片区 -->
    <div class="cards">
      <div class="card"><div class="num">{{ stat.card.user }}</div><div class="label">用户总数</div></div>
      <div class="card"><div class="num">{{ stat.card.song }}</div><div class="label">歌曲总数</div></div>
      <div class="card"><div class="num">{{ stat.card.playlist }}</div><div class="label">歌单总数</div></div>
      <div class="card"><div class="num">{{ stat.card.comment }}</div><div class="label">评论总数</div></div>
      <div class="card"><div class="num">{{ stat.card.singer }}</div><div class="label">歌手总数</div></div>
    </div>
    <!-- 图表区 -->
    <div class="charts">
      <div class="chart-box">
        <div class="t">用户性别分布</div>
        <div id="chart-gender" class="chart" />
      </div>
      <div class="chart-box">
        <div class="t">各分类歌曲数量</div>
        <div id="chart-category" class="chart" />
      </div>
      <div class="chart-box">
        <div class="t">最近 7 日新增用户</div>
        <div id="chart-user" class="chart" />
      </div>
      <div class="chart-box">
        <div class="t">最近 7 日新增评论</div>
        <div id="chart-comment" class="chart" />
      </div>
      <div class="chart-box">
        <div class="t">歌手作品 Top10</div>
        <div id="chart-singer" class="chart" />
      </div>
      <div class="chart-box hot">
        <div class="t">热门歌曲播放榜 Top10</div>
        <div class="hot-list">
          <div v-for="(s, i) in stat.hotSongs" :key="i" class="hot-item">
            <span class="rk" :class="{ top: i < 3 }">{{ i + 1 }}</span>
            <span class="nm">{{ s.name }}</span>
            <span class="sg">{{ s.singer }}</span>
            <span class="pc">{{ s.play_count }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.dashboard { display: flex; flex-direction: column; height: calc(100vh - 60px - 64px - 40px); }
.cards { display: grid; grid-template-columns: repeat(5, 1fr); gap: 14px; margin-bottom: 14px; }
.card {
  background: #fff; border-radius: 8px; padding: 14px 18px;
  box-shadow: 0 1px 4px rgba(0,0,0,.05);
  display: flex; flex-direction: column; justify-content: center;
}
.num { font-size: 24px; font-weight: 700; color: #c20c0c; }
.label { font-size: 12px; color: #888; margin-top: 4px; }
.charts {
  flex: 1; min-height: 0;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: 1fr 1fr;
  gap: 14px;
}
.chart-box {
  background: #fff; border-radius: 8px; padding: 12px;
  display: flex; flex-direction: column; min-height: 0;
  box-shadow: 0 1px 4px rgba(0,0,0,.05);
}
.chart-box .t { font-size: 13px; font-weight: 600; color: #333; margin-bottom: 6px; }
.chart { flex: 1; min-height: 0; }
.hot { overflow: hidden; }
.hot-list { flex: 1; overflow: auto; }
.hot-item { display: flex; align-items: center; padding: 5px 0; font-size: 12px; border-bottom: 1px dashed #eee; }
.rk { width: 22px; color: #999; font-weight: 600; }
.rk.top { color: #c20c0c; }
.nm { flex: 1; color: #333; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.sg { width: 60px; color: #999; }
.pc { width: 60px; text-align: right; color: #c20c0c; }
</style>
