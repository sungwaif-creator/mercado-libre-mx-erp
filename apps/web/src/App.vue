<script setup lang="ts">
import { onMounted, ref } from 'vue'

type Overview = {
  data_mode: string
  currency: string
  sales: { order_amount: number; paid_amount: number; refund_amount: number; net_sales: number }
  notice: string
}

const overview = ref<Overview | null>(null)
const apiStatus = ref('正在连接本地 API…')

const money = (value: number) =>
  new Intl.NumberFormat('es-MX', { style: 'currency', currency: 'MXN', maximumFractionDigits: 0 }).format(value)

onMounted(async () => {
  try {
    const response = await fetch('http://localhost:8000/api/v1/demo/overview')
    if (!response.ok) throw new Error('API unavailable')
    overview.value = await response.json()
    apiStatus.value = 'API 已连接'
  } catch {
    apiStatus.value = 'API 尚未启动 — 请先运行 Docker Compose'
  }
})
</script>

<template>
  <main class="shell">
    <header class="topbar">
      <div class="brand-mark">ML</div>
      <div>
        <p class="eyebrow">INTERNAL OPERATIONS PLATFORM</p>
        <h1>Mercado Libre México ERP</h1>
      </div>
      <span class="status">{{ apiStatus }}</span>
    </header>

    <section class="intro">
      <div>
        <p class="eyebrow">BUSINESS OVERVIEW / 总览</p>
        <h2>经营数据中心</h2>
        <p>多店铺经营、库存成本、利润核算与任务审批统一管理。</p>
      </div>
      <span class="demo-tag">SIMULATED DATA</span>
    </section>

    <section v-if="overview" class="metrics">
      <article class="metric"><span>下单金额</span><strong>{{ money(overview.sales.order_amount) }}</strong></article>
      <article class="metric"><span>已付款金额</span><strong>{{ money(overview.sales.paid_amount) }}</strong></article>
      <article class="metric"><span>退款金额</span><strong>{{ money(overview.sales.refund_amount) }}</strong></article>
      <article class="metric highlight"><span>退款后净销售额</span><strong>{{ money(overview.sales.net_sales) }}</strong></article>
    </section>
    <section v-else class="empty">等待演示数据…</section>

    <section class="notice">
      <strong>开发环境提示</strong>
      <p>{{ overview?.notice ?? '此页面目前展示开发框架状态。' }}</p>
      <p>当前未连接任何 Mercado Libre 店铺；不会请求真实平台 API。</p>
    </section>

    <footer>ERP Foundation · v0.1.0 · MXN reporting baseline</footer>
  </main>
</template>
