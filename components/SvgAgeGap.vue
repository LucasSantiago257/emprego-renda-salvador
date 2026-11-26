<script setup lang="ts">
import { presentationData } from '../data/presentation_data'

const ages = [
  presentationData.ageGroups[1], // 18–24 anos
  presentationData.ageGroups[2], // 25–39 anos
  presentationData.ageGroups[3], // 40–59 anos
  presentationData.ageGroups[4], // 60+ anos
  presentationData.ageGroups[0], // 14–17 anos
]

const W = 880
const H = 224
const rowH = 38
const startY = 30
const maxPct = 95
const rateStart = 128
const rateW = 340
const incStart = 550
const incW = 240
const maxInc = 4600

const pctW = (v: number) => (v / maxPct) * rateW
const incBarW = (v: number) => (v / maxInc) * incW
</script>

<template>
  <div class="bg-white border border-slate-200 rounded-xl px-4 py-2.5 shadow-sm">
    <div class="flex items-center justify-between mb-1">
      <div class="text-[0.76rem] font-bold text-[#0f2942]">
        Salvador por Faixa Etária — Desocupação, Informalidade e Renda Real (Média 2026*)
      </div>
      <div class="flex items-center gap-3 text-[0.66rem] font-semibold text-slate-600">
        <span class="flex items-center gap-1"><i class="w-2.5 h-2.5 rounded-sm bg-[#dc2626] inline-block" /> Desocupação (%)</span>
        <span class="flex items-center gap-1"><i class="w-2.5 h-2.5 rounded-sm bg-[#d97706] inline-block" /> Informalidade (%)</span>
        <span class="flex items-center gap-1"><i class="w-2.5 h-2.5 rounded-sm bg-[#0f2942] inline-block" /> Renda Real (R$)</span>
      </div>
    </div>

    <svg :viewBox="`0 0 ${W} ${H}`" class="w-full h-[206px]">
      <!-- Column Headers -->
      <text x="8" y="16" fill="#475569" style="font-size: 10.5px; font-weight: 700">FAIXA ETÁRIA</text>
      <text :x="rateStart" y="16" fill="#475569" style="font-size: 10.5px; font-weight: 700">DESOCUPAÇÃO &amp; INFORMALIDADE (%)</text>
      <text :x="incStart" y="16" fill="#475569" style="font-size: 10.5px; font-weight: 700">RENDA MÉDIA REAL (R$)</text>
      <line x1="8" y1="23" :x2="W - 8" y2="23" stroke="#e2e8f0" stroke-width="1" />

      <g v-for="(a, idx) in ages" :key="a.key" :transform="`translate(0, ${startY + idx * rowH})`">
        <rect
          v-if="a.key === '18–24 anos'"
          x="2"
          y="-2"
          :width="W - 4"
          :height="rowH - 3"
          rx="8"
          fill="#fef2f2"
          stroke="#fecaca"
          stroke-width="1"
        />

        <!-- Age label -->
        <text
          x="10"
          y="14"
          :fill="a.key === '18–24 anos' ? '#b91c1c' : '#0f2942'"
          style="font-size: 12px; font-weight: 800"
        >
          {{ a.key }}
        </text>
        <text x="10" y="27" fill="#64748b" style="font-size: 9.2px; font-weight: 500">
          {{ a.key === '18–24 anos' ? '41k desoc. (34,5%)' : a.key === '14–17 anos' ? 'CV amostral alto*' : `${a.ocupados_mil_2025}k ocup.` }}
        </text>

        <!-- Unemployment bar -->
        <rect :x="rateStart" y="3" :width="rateW" height="11" rx="3" fill="#f1f5f9" />
        <rect
          :x="rateStart"
          y="3"
          :width="pctW(a.desoc_2026 || 0)"
          height="11"
          rx="3"
          :fill="a.key === '18–24 anos' ? '#dc2626' : '#ef4444'"
        />
        <text
          :x="rateStart + pctW(a.desoc_2026 || 0) + 6"
          y="12"
          fill="#b91c1c"
          style="font-size: 10.5px; font-weight: 800"
        >
          {{ a.desoc_2026 }}%
        </text>

        <!-- Informality bar -->
        <rect :x="rateStart" y="18" :width="rateW" height="11" rx="3" fill="#f1f5f9" />
        <rect
          :x="rateStart"
          y="18"
          :width="pctW(a.informal_2026 || 0)"
          height="11"
          rx="3"
          :fill="a.key === '60+ anos' || a.key === '18–24 anos' ? '#d97706' : '#f59e0b'"
        />
        <text
          :x="rateStart + pctW(a.informal_2026 || 0) + 6"
          y="27"
          fill="#b45309"
          style="font-size: 10.5px; font-weight: 700"
        >
          {{ a.informal_2026 }}%
        </text>

        <!-- Income bar -->
        <rect :x="incStart" y="9" :width="incW" height="15" rx="4" fill="#f1f5f9" />
        <rect
          :x="incStart"
          y="9"
          :width="incBarW(a.renda_2026)"
          height="15"
          rx="4"
          :fill="a.key === '18–24 anos' ? '#dc2626' : '#0f2942'"
        />
        <text
          :x="incStart + incBarW(a.renda_2026) + 7"
          y="20.5"
          :fill="a.key === '18–24 anos' ? '#b91c1c' : '#0f2942'"
          style="font-size: 11px; font-weight: 800"
        >
          R$ {{ a.renda_2026.toLocaleString('pt-BR') }}
        </text>
      </g>
    </svg>
  </div>
</template>
