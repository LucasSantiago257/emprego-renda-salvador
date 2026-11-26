<script setup lang="ts">
import { ref } from 'vue'
import { presentationData } from '../data/presentation_data'

const q = presentationData.quarterly
const hovered = ref<number | null>(null)

const W = 880
const H = 236
const pad = { top: 22, right: 136, bottom: 28, left: 40 }
const plotW = W - pad.left - pad.right
const plotH = H - pad.top - pad.bottom
const maxY = 45

const xAt = (i: number) => pad.left + (i / (q.labels.length - 1)) * plotW
const yAt = (v: number) => pad.top + plotH - (v / maxY) * plotH

const toPath = (arr: readonly (number | null)[]) =>
  arr
    .map((v, i) => (v == null ? '' : `${i === 0 ? 'M' : 'L'}${xAt(i).toFixed(1)},${yAt(v).toFixed(1)}`))
    .join(' ')

const toArea = (arr: readonly (number | null)[]) => {
  const line = toPath(arr)
  const lastX = xAt(arr.length - 1).toFixed(1)
  const firstX = xAt(0).toFixed(1)
  const baseY = (pad.top + plotH).toFixed(1)
  return `${line} L${lastX},${baseY} L${firstX},${baseY} Z`
}

const infPath = toPath(q.informalidade_ssa)
const subPath = toPath(q.subutilizacao_ssa)
const subArea = toArea(q.subutilizacao_ssa)
const desPath = toPath(q.desocupacao_ssa)
const brPath = toPath(q.desocupacao_br)

const lastIdx = q.labels.length - 1
const peakIdx = 1 // 3T/22 = 17.9%
</script>

<template>
  <div class="bg-white border border-slate-200 rounded-xl px-4 py-2.5 shadow-sm">
    <div class="flex items-center justify-between mb-1">
      <div class="text-[0.76rem] font-bold text-[#0f2942]">
        Salvador (BA): Desocupação, Subutilização e Informalidade — 2T/2022 a 3T/2026 (%)
      </div>
      <div class="flex items-center gap-3 text-[0.66rem] font-semibold text-slate-600">
        <span class="flex items-center gap-1"><i class="w-2.5 h-2.5 rounded-sm bg-[#d97706] inline-block" /> Informalidade</span>
        <span class="flex items-center gap-1"><i class="w-2.5 h-2.5 rounded-sm bg-[#0d9488] inline-block" /> Subutilização</span>
        <span class="flex items-center gap-1"><i class="w-2.5 h-2.5 rounded-sm bg-[#dc2626] inline-block" /> Desocupação SSA</span>
        <span class="flex items-center gap-1"><i class="w-3 h-0.5 border-t-2 border-dashed border-slate-400 inline-block" /> Desoc. Brasil</span>
      </div>
    </div>

    <svg :viewBox="`0 0 ${W} ${H}`" class="w-full h-[212px]">
      <defs>
        <linearGradient id="subFill" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#0d9488" stop-opacity="0.16" />
          <stop offset="100%" stop-color="#0d9488" stop-opacity="0.01" />
        </linearGradient>
      </defs>

      <!-- Horizontal grid -->
      <g v-for="tick in [0, 10, 20, 30, 40]" :key="tick">
        <line
          :x1="pad.left"
          :y1="yAt(tick)"
          :x2="W - pad.right"
          :y2="yAt(tick)"
          stroke="#e2e8f0"
          :stroke-dasharray="tick === 0 ? undefined : '4,4'"
          stroke-width="1"
        />
        <text :x="pad.left - 8" :y="yAt(tick) + 3.5" text-anchor="end" fill="#64748b" style="font-size: 10.5px; font-weight: 500">
          {{ tick }}%
        </text>
      </g>

      <!-- Area under subutilization -->
      <path :d="subArea" fill="url(#subFill)" />

      <!-- Benchmark Brasil -->
      <path :d="brPath" fill="none" stroke="#94a3b8" stroke-width="1.8" stroke-dasharray="5,4" />

      <!-- Main lines -->
      <path :d="infPath" fill="none" stroke="#d97706" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round" />
      <path :d="subPath" fill="none" stroke="#0d9488" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" />
      <path :d="desPath" fill="none" stroke="#dc2626" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" />

      <!-- Peak annotation 3T/22 -->
      <circle :cx="xAt(peakIdx)" :cy="yAt(q.desocupacao_ssa[peakIdx]!)" r="4" fill="#dc2626" stroke="#fff" stroke-width="1.5" />
      <text :x="xAt(peakIdx) + 7" :y="yAt(q.desocupacao_ssa[peakIdx]!) - 7" fill="#b91c1c" style="font-size: 10.5px; font-weight: 700">
        Pico: 17,9% (3T/22)
      </text>

      <!-- Direct endpoint labels -->
      <g>
        <circle :cx="xAt(lastIdx)" :cy="yAt(q.informalidade_ssa[lastIdx]!)" r="4.2" fill="#d97706" stroke="#fff" stroke-width="1.5" />
        <text :x="xAt(lastIdx) + 9" :y="yAt(q.informalidade_ssa[lastIdx]!) + 4" fill="#b45309" style="font-size: 11px; font-weight: 800">
          39,5% Informal
        </text>

        <circle :cx="xAt(lastIdx)" :cy="yAt(q.subutilizacao_ssa[lastIdx]!)" r="4.2" fill="#0d9488" stroke="#fff" stroke-width="1.5" />
        <text :x="xAt(lastIdx) + 9" :y="yAt(q.subutilizacao_ssa[lastIdx]!) + 4" fill="#0f766e" style="font-size: 11px; font-weight: 800">
          18,4% Subutil.
        </text>

        <circle :cx="xAt(lastIdx)" :cy="yAt(q.desocupacao_ssa[lastIdx]!)" r="4.2" fill="#dc2626" stroke="#fff" stroke-width="1.5" />
        <text :x="xAt(lastIdx) + 9" :y="yAt(q.desocupacao_ssa[lastIdx]!) + 2" fill="#b91c1c" style="font-size: 11px; font-weight: 800">
          8,1% Desoc.
        </text>

        <text :x="xAt(lastIdx) + 9" :y="yAt(q.desocupacao_br[lastIdx]!) + 11" fill="#64748b" style="font-size: 10px; font-weight: 600">
          5,1% Brasil
        </text>
      </g>

      <!-- Interactive hover zones -->
      <g v-for="(lbl, i) in q.labels" :key="lbl">
        <rect
          :x="xAt(i) - plotW / (q.labels.length * 2)"
          :y="pad.top"
          :width="plotW / q.labels.length"
          :height="plotH"
          fill="transparent"
          class="cursor-crosshair"
          @mouseenter="hovered = i"
          @mouseleave="hovered = null"
        />
        <text
          v-if="i === 0 || i === 3 || i === 7 || i === 11 || i === 15 || i === lastIdx"
          :x="xAt(i)"
          :y="H - 7"
          text-anchor="middle"
          fill="#475569"
          style="font-size: 10.5px; font-weight: 600"
        >
          {{ lbl }}
        </text>
      </g>

      <!-- Hover guideline & callout -->
      <g v-if="hovered !== null">
        <line :x1="xAt(hovered)" :y1="pad.top" :x2="xAt(hovered)" :y2="pad.top + plotH" stroke="#0f2942" stroke-width="1" stroke-dasharray="3,3" opacity="0.5" />
        <rect
          :x="Math.min(Math.max(xAt(hovered) - 76, pad.left), W - pad.right - 156)"
          :y="pad.top - 2"
          width="158"
          height="50"
          rx="6"
          fill="#0f2942"
          opacity="0.96"
        />
        <text
          :x="Math.min(Math.max(xAt(hovered) - 68, pad.left + 8), W - pad.right - 148)"
          :y="pad.top + 13"
          fill="#5eead4"
          style="font-size: 10px; font-weight: 700"
        >
          {{ q.labels[hovered] }} · Salvador
        </text>
        <text
          :x="Math.min(Math.max(xAt(hovered) - 68, pad.left + 8), W - pad.right - 148)"
          :y="pad.top + 27"
          fill="#ffffff"
          style="font-size: 9.5px"
        >
          Desoc: {{ q.desocupacao_ssa[hovered] }}% | Sub: {{ q.subutilizacao_ssa[hovered] }}%
        </text>
        <text
          :x="Math.min(Math.max(xAt(hovered) - 68, pad.left + 8), W - pad.right - 148)"
          :y="pad.top + 40"
          fill="#fcd34d"
          style="font-size: 9.5px"
        >
          Informal: {{ q.informalidade_ssa[hovered] }}% | R$ {{ q.renda_real_ssa[hovered]?.toLocaleString('pt-BR') }}
        </text>
      </g>
    </svg>
  </div>
</template>
