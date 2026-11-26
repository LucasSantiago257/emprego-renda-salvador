<script setup lang="ts">
import { presentationData } from '../data/presentation_data'

const sectors = presentationData.cagedSectors2025.slice(0, 4)
const ed = [
  presentationData.education2025[6], // Sup. comp.
  presentationData.education2025[5], // Sup. incomp.
  presentationData.education2025[4], // Médio comp.
  presentationData.education2025[3], // Médio incomp.
  presentationData.education2025[1], // Fund. incomp.
]
</script>

<template>
  <div class="grid grid-cols-2 gap-3">
    <!-- Left: Novo CAGED Sectoral 2025 -->
    <div class="bg-white border border-slate-200 rounded-xl px-3.5 py-2.5 shadow-sm">
      <div class="text-[0.75rem] font-bold text-[#0f2942] mb-1.5">
        Onde nascem as vagas CLT (CAGED 2025: +30.441)
      </div>
      <svg viewBox="0 0 420 148" class="w-full h-[142px]">
        <g v-for="(s, i) in sectors" :key="s.setor" :transform="`translate(0, ${i * 35 + 4})`">
          <text x="0" y="13" fill="#0f2942" style="font-size: 11.5px; font-weight: 700">{{ s.setor }}</text>
          <text x="418" y="13" text-anchor="end" fill="#0f2942" style="font-size: 11.5px; font-weight: 800">
            +{{ s.saldo.toLocaleString('pt-BR') }} ({{ s.participacao_pct }}%)
          </text>
          <rect x="0" y="19" width="418" height="10" rx="5" fill="#f1f5f9" />
          <rect
            x="0"
            y="19"
            :width="Math.max((s.participacao_pct / 80) * 418, 12)"
            height="10"
            rx="5"
            :fill="i === 0 ? '#0f2942' : i === 1 ? '#0d9488' : i === 2 ? '#0284c7' : '#d97706'"
          />
        </g>
      </svg>
    </div>

    <!-- Right: Education Premium -->
    <div class="bg-white border border-slate-200 rounded-xl px-3.5 py-2.5 shadow-sm">
      <div class="text-[0.75rem] font-bold text-[#0f2942] mb-1.5">
        Prêmio Educacional em Salvador (Renda Real 2025)
      </div>
      <svg viewBox="0 0 420 148" class="w-full h-[142px]">
        <g v-for="(e, i) in ed" :key="e.nivel" :transform="`translate(0, ${i * 28 + 3})`">
          <text x="0" y="14" fill="#334155" style="font-size: 10.8px; font-weight: 700">{{ e.nivel }}</text>
          <rect x="102" y="4" width="228" height="14" rx="4" fill="#f1f5f9" />
          <rect
            x="102"
            y="4"
            :width="(e.renda_2025 / 6800) * 228"
            height="14"
            rx="4"
            :fill="i === 0 ? '#0f2942' : i === 2 ? '#dc2626' : '#0d9488'"
          />
          <text :x="108 + (e.renda_2025 / 6800) * 228" y="15" :fill="i === 2 ? '#b91c1c' : '#0f2942'" style="font-size: 10.5px; font-weight: 800">
            R$ {{ e.renda_2025.toLocaleString('pt-BR') }}
          </text>
        </g>
      </svg>
    </div>
  </div>
</template>
