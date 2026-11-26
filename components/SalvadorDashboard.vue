<script setup lang="ts">
import { ref, computed } from 'vue'
import { presentationData } from '../data/presentation_data'

type SegmentKey = '18–24 anos' | '25–39 anos' | '40–59 anos' | '60+ anos' | 'Todos'

const selected = ref<SegmentKey>('18–24 anos')

const segments: { key: SegmentKey; tag: string }[] = [
  { key: '18–24 anos', tag: 'Foco Crítico' },
  { key: '25–39 anos', tag: 'Adultos Jovens' },
  { key: '40–59 anos', tag: 'Núcleo Ocupado' },
  { key: '60+ anos', tag: 'Curva em U' },
  { key: 'Todos', tag: 'Total Salvador' },
]

const profiles: Record<
  SegmentKey,
  {
    desoc2025: number
    desoc2026: number
    informal2026: number
    renda2026: number
    ocupadosMil: number
    desocupadosMil: number
    riskLevel: string
    riskClass: string
    headline: string
    action: string
  }
> = {
  '18–24 anos': {
    desoc2025: 22.6,
    desoc2026: 23.3,
    informal2026: 51.7,
    renda2026: 1762,
    ocupadosMil: 141.0,
    desocupadosMil: 41.0,
    riskLevel: 'Alerta Máximo · Prioridade 1',
    riskClass: 'bg-red-100 text-red-800',
    headline: 'Concentram 34,5% de todos os desocupados de Salvador, com taxa 3,6× maior que adultos 40–59 anos.',
    action: 'Abrir trilha Jovem (Treinar p/ Empregar) 60 dias antes do Verão/Carnaval + busca ativa via CRAS/SIMM.',
  },
  '25–39 anos': {
    desoc2025: 6.8,
    desoc2026: 10.4,
    informal2026: 34.6,
    renda2026: 3205,
    ocupadosMil: 430.3,
    desocupadosMil: 31.3,
    riskLevel: 'Atenção à Progressão',
    riskClass: 'bg-amber-100 text-amber-800',
    headline: 'Menor informalidade (34,6%), mas vulnerável à rotatividade em comércio/serviços e teto salarial sem superior.',
    action: 'Escalar requalificação técnica intermediária (dados, logística, gestão) via parceria SENAI/SENAC.',
  },
  '40–59 anos': {
    desoc2025: 6.1,
    desoc2026: 6.4,
    informal2026: 34.4,
    renda2026: 4014,
    ocupadosMil: 558.3,
    desocupadosMil: 35.8,
    riskLevel: 'Estabilidade Relativa',
    riskClass: 'bg-emerald-100 text-emerald-800',
    headline: 'Base da força de trabalho (44% dos ocupados), com maior formalização e renda acima da média municipal.',
    action: 'Combater etarismo na recolocação (50+) com certificação de competências e formalização assistida.',
  },
  '60+ anos': {
    desoc2025: 4.0,
    desoc2026: 3.3,
    informal2026: 47.6,
    renda2026: 4248,
    ocupadosMil: 124.0,
    desocupadosMil: 5.3,
    riskLevel: 'Informalidade em U',
    riskClass: 'bg-amber-100 text-amber-800',
    headline: 'Menor desocupação (3,3%), mas informalidade volta a subir (47,6%–50,7%) pela permanência sem vínculo formal.',
    action: 'Oferecer orientação previdenciária, inclusão digital e microcrédito produtivo orientado.',
  },
  Todos: {
    desoc2025: 8.6,
    desoc2026: 9.9,
    informal2026: 38.2,
    renda2026: 3540,
    ocupadosMil: 1261.8,
    desocupadosMil: 119.0,
    riskLevel: 'Transição Estrutural',
    riskClass: 'bg-sky-100 text-sky-800',
    headline: 'Desocupação atingiu mínima de 8,1% no 3T/2026, mas 501 mil trabalhadores seguem na informalidade.',
    action: 'Integrar dados do SIMM + CAGED para converter picos sazonais de Serviços em vínculos CLT duradouros.',
  },
}

const current = computed(() => profiles[selected.value])
const sectors = presentationData.cagedSectors2025.slice(0, 4)
</script>

<template>
  <div class="bg-white border border-slate-200 rounded-xl shadow-sm p-3 flex flex-col gap-2.5" @click.stop>
    <div class="flex items-center justify-between gap-2 pb-2 border-b border-slate-200">
      <div class="flex flex-wrap gap-1.5">
        <button
          v-for="seg in segments"
          :key="seg.key"
          @click="selected = seg.key"
          class="px-2.5 py-1 rounded-lg text-[0.7rem] font-semibold transition-all cursor-pointer border"
          :class="
            selected === seg.key
              ? 'bg-[#0f2942] text-white border-[#0f2942]'
              : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
          "
        >
          {{ seg.key }}
        </button>
      </div>
      <span class="text-[0.65rem] font-bold px-2.5 py-1 rounded-full shrink-0" :class="current.riskClass">
        {{ current.riskLevel }}
      </span>
    </div>

    <div class="grid grid-cols-4 gap-2">
      <div class="bg-slate-50 border border-slate-200 rounded-lg px-2.5 py-2">
        <div class="text-[0.6rem] font-bold text-slate-500 uppercase">Desocupação (2026*)</div>
        <div class="text-xl font-extrabold text-[#dc2626] leading-tight mt-0.5">{{ current.desoc2026.toFixed(1) }}%</div>
        <div class="text-[0.62rem] text-slate-500">Média 2025: {{ current.desoc2025.toFixed(1) }}%</div>
      </div>
      <div class="bg-slate-50 border border-slate-200 rounded-lg px-2.5 py-2">
        <div class="text-[0.6rem] font-bold text-slate-500 uppercase">Informalidade (2026*)</div>
        <div class="text-xl font-extrabold text-[#d97706] leading-tight mt-0.5">{{ current.informal2026.toFixed(1) }}%</div>
        <div class="text-[0.62rem] text-slate-500">Sem carteira / sem CNPJ</div>
      </div>
      <div class="bg-slate-50 border border-slate-200 rounded-lg px-2.5 py-2">
        <div class="text-[0.6rem] font-bold text-slate-500 uppercase">Renda Real (2026*)</div>
        <div class="text-xl font-extrabold text-[#0f2942] leading-tight mt-0.5">R$ {{ current.renda2026.toLocaleString('pt-BR') }}</div>
        <div class="text-[0.62rem] text-slate-500">Habitual todos os trabalhos</div>
      </div>
      <div class="bg-slate-50 border border-slate-200 rounded-lg px-2.5 py-2">
        <div class="text-[0.6rem] font-bold text-slate-500 uppercase">Contingente (2025)</div>
        <div class="text-xl font-extrabold text-[#0d9488] leading-tight mt-0.5">{{ current.ocupadosMil.toFixed(0) }}k</div>
        <div class="text-[0.62rem] text-slate-500">Desocupados: {{ current.desocupadosMil.toFixed(1) }}k</div>
      </div>
    </div>

    <div class="grid grid-cols-12 gap-2.5">
      <div class="col-span-7 flex flex-col gap-2">
        <div class="bg-[#f0fdfa] border border-[#99f6e4] rounded-lg px-3 py-2">
          <div class="text-[0.62rem] font-bold uppercase text-[#0f766e]">Diagnóstico — {{ selected }}</div>
          <div class="text-[0.74rem] text-slate-800 leading-snug mt-0.5">{{ current.headline }}</div>
        </div>
        <div class="bg-[#fffbeb] border border-[#fde68a] rounded-lg px-3 py-2">
          <div class="text-[0.62rem] font-bold uppercase text-[#b45309]">Ação Recomendada (SEMDEC / SIMM)</div>
          <div class="text-[0.74rem] text-slate-800 leading-snug mt-0.5">{{ current.action }}</div>
        </div>
      </div>

      <div class="col-span-5 bg-slate-50 border border-slate-200 rounded-lg px-3 py-2">
        <div class="text-[0.62rem] font-bold uppercase text-[#0f2942] mb-1.5">
          Vagas Formais por Setor (CAGED 2025: +30.441)
        </div>
        <div class="flex flex-col gap-1.5">
          <div v-for="sec in sectors" :key="sec.setor" class="flex flex-col gap-0.5">
            <div class="flex justify-between text-[0.67rem] font-medium text-slate-700">
              <span>{{ sec.setor }}</span>
              <span class="font-bold text-[#0f2942]">+{{ sec.saldo.toLocaleString('pt-BR') }} ({{ sec.participacao_pct }}%)</span>
            </div>
            <div class="w-full h-1.5 bg-slate-200 rounded-full overflow-hidden">
              <div class="h-full rounded-full bg-[#0d9488]" :style="{ width: `${Math.max(sec.participacao_pct, 4)}%` }" />
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
