<script setup lang="ts">
const histVals = [36.2, 36.2, 25.3, 22.6, 23.3]
const inertiaVals = [23.3, 24.5, 25.8, 26.9, 28.0]
const actionVals = [23.3, 19.5, 16.2, 13.8, 12.0]

const allYears = ['2022', '2023', '2024', '2025', '2026*', '2027', '2028', '2029', '2030']
const W = 880
const H = 195
const pad = { top: 22, right: 162, bottom: 26, left: 42 }
const plotW = W - pad.left - pad.right
const plotH = H - pad.top - pad.bottom

const xAt = (i: number) => pad.left + (i / (allYears.length - 1)) * plotW
const yAt = (v: number) => pad.top + plotH - (v / 42) * plotH

const histPath = histVals.map((v, i) => `${i === 0 ? 'M' : 'L'}${xAt(i)},${yAt(v)}`).join(' ')
const inertiaPath = inertiaVals.map((v, i) => `${i === 0 ? 'M' : 'L'}${xAt(i + 4)},${yAt(v)}`).join(' ')
const actionPath = actionVals.map((v, i) => `${i === 0 ? 'M' : 'L'}${xAt(i + 4)},${yAt(v)}`).join(' ')

const gapPoly = [
  ...inertiaVals.map((v, i) => `${xAt(i + 4)},${yAt(v)}`),
  ...[...actionVals].reverse().map((v, i) => `${xAt(8 - i)},${yAt(v)}`),
].join(' ')
</script>

<template>
  <div class="bg-white border border-slate-200 rounded-xl px-4 py-2 shadow-sm">
    <div class="flex items-center justify-between mb-1">
      <div class="text-[0.75rem] font-bold text-[#0f2942]">
        Desocupação Juvenil (18–24 anos) em Salvador: Realizado IBGE (2022–2026*) vs. Cenários Ilustrativos (2027–2030)
      </div>
      <span class="ssa-pill ssa-pill-amber">Simulação Estratégica</span>
    </div>

    <svg :viewBox="`0 0 ${W} ${H}`" class="w-full h-[178px]">
      <!-- Grid -->
      <g v-for="t in [0, 10, 20, 30, 40]" :key="t">
        <line :x1="pad.left" :y1="yAt(t)" :x2="W - pad.right" :y2="yAt(t)" stroke="#e2e8f0" stroke-dasharray="4,4" />
        <text :x="pad.left - 8" :y="yAt(t) + 3.5" text-anchor="end" fill="#64748b" style="font-size: 10px">{{ t }}%</text>
      </g>

      <!-- Divider at 2026* -->
      <line :x1="xAt(4)" :y1="pad.top - 4" :x2="xAt(4)" :y2="pad.top + plotH" stroke="#94a3b8" stroke-dasharray="3,3" stroke-width="1.2" />
      <text :x="xAt(4) + 6" :y="pad.top + 8" fill="#64748b" style="font-size: 9.5px; font-weight: 700">Horizonte Preditivo →</text>

      <!-- Shaded divergence cone -->
      <polygon :points="gapPoly" fill="#fecaca" opacity="0.28" />

      <!-- Lines -->
      <path :d="histPath" fill="none" stroke="#0f2942" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" />
      <path :d="inertiaPath" fill="none" stroke="#dc2626" stroke-width="2.8" stroke-dasharray="6,4" stroke-linecap="round" />
      <path :d="actionPath" fill="none" stroke="#0d9488" stroke-width="3" stroke-linecap="round" />

      <!-- Dots & labels -->
      <circle :cx="xAt(0)" :cy="yAt(36.2)" r="3.5" fill="#0f2942" />
      <text :x="xAt(0) + 6" :y="yAt(36.2) - 5" fill="#0f2942" style="font-size: 10px; font-weight: 700">36,2%</text>

      <circle :cx="xAt(4)" :cy="yAt(23.3)" r="4.5" fill="#0f2942" stroke="#fff" stroke-width="1.5" />
      <text :x="xAt(4) - 6" :y="yAt(23.3) - 9" text-anchor="end" fill="#0f2942" style="font-size: 10.5px; font-weight: 800">23,3% (Atual)</text>

      <circle :cx="xAt(8)" :cy="yAt(28.0)" r="4.5" fill="#dc2626" stroke="#fff" stroke-width="1.5" />
      <text :x="xAt(8) + 8" :y="yAt(28.0) + 4" fill="#b91c1c" style="font-size: 11px; font-weight: 800">~28% Sem Remediação</text>

      <circle :cx="xAt(8)" :cy="yAt(12.0)" r="4.5" fill="#0d9488" stroke="#fff" stroke-width="1.5" />
      <text :x="xAt(8) + 8" :y="yAt(12.0) + 4" fill="#0f766e" style="font-size: 11px; font-weight: 800">~12% Com Intervenção</text>

      <!-- X Axis -->
      <text v-for="(y, i) in allYears" :key="y" :x="xAt(i)" :y="H - 7" text-anchor="middle" fill="#475569" style="font-size: 10.5px; font-weight: 600">
        {{ y }}
      </text>
    </svg>
  </div>
</template>
