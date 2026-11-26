<script setup lang="ts">
import { ref, computed } from 'vue'
import { vagasSalvador, type VagaSalvador } from '../data/vagas_data'

type ViewMode = 'table' | 'bars' | 'pie'
type GroupKey = 'setor' | 'escolaridade' | 'experiencia' | 'especialidade' | 'fonte'
type MetricKey = 'perfis' | 'postos' | 'salario'

const viewMode = ref<ViewMode>('table')
const groupBy = ref<GroupKey>('setor')
const metric = ref<MetricKey>('perfis')

const fonte = ref<string>('Todas')
const setor = ref<string>('Todos')
const escolaridade = ref<string>('Todas')
const expFiltro = ref<'todas' | 'sem' | 'com'>('todas')
const busca = ref<string>('')
const sortBy = ref<'salario' | 'qtd'>('salario')
const sortDir = ref<'desc' | 'asc'>('desc')
const hoveredSlice = ref<string | null>(null)

const fontes = ['Todas', 'SineBahia', 'SIMM Salvador']
const setores = ['Todos', 'Serviços', 'Logística', 'Comércio', 'Indústria', 'Construção Civil', 'Saúde']
const escolaridades = ['Todas', 'Fundamental', 'Médio', 'Técnico', 'Superior']

const palette = ['#0f2942', '#0d9488', '#d97706', '#0284c7', '#dc2626', '#7c3aed', '#475569', '#059669']

const filtered = computed<VagaSalvador[]>(() => {
  const q = busca.value.trim().toLowerCase()
  const list = vagasSalvador.filter((v) => {
    if (fonte.value !== 'Todas' && v.fonte !== fonte.value) return false
    if (setor.value !== 'Todos' && v.setor !== setor.value) return false
    if (escolaridade.value !== 'Todas' && v.escolaridade !== escolaridade.value) return false
    if (expFiltro.value === 'sem' && !v.aceitaSemExp) return false
    if (expFiltro.value === 'com' && v.aceitaSemExp) return false
    if (q) {
      const hay = `${v.cargo} ${v.especialidade} ${v.skills} ${v.setor} ${v.fonte}`.toLowerCase()
      if (!hay.includes(q)) return false
    }
    return true
  })

  return [...list].sort((a, b) => {
    if (sortBy.value === 'qtd') {
      return sortDir.value === 'desc' ? b.qtdVagas - a.qtdVagas : a.qtdVagas - b.qtdVagas
    }
    const sa = a.salario ?? -1
    const sb = b.salario ?? -1
    if (sa === -1 && sb === -1) return b.qtdVagas - a.qtdVagas
    if (sa === -1) return 1
    if (sb === -1) return -1
    return sortDir.value === 'desc' ? sb - sa : sa - sb
  })
})

const totalPostos = computed(() => filtered.value.reduce((acc, v) => acc + v.qtdVagas, 0))

const withSalary = computed(() => filtered.value.filter((v) => v.salario !== null))

const avgSalary = computed(() => {
  if (!withSalary.value.length) return 0
  return Math.round(withSalary.value.reduce((acc, v) => acc + (v.salario || 0), 0) / withSalary.value.length)
})

const pctExigeExp = computed(() => {
  if (!filtered.value.length) return 0
  const req = filtered.value.filter((v) => !v.aceitaSemExp).length
  return Math.round((req / filtered.value.length) * 100)
})

interface GroupStat {
  label: string
  perfis: number
  postos: number
  avgSal: number
  salCount: number
  value: number
  pct: number
  color: string
}

const grouped = computed<GroupStat[]>(() => {
  const map = new Map<string, { perfis: number; postos: number; salSum: number; salCount: number }>()
  for (const v of filtered.value) {
    let key = ''
    if (groupBy.value === 'setor') key = v.setor
    else if (groupBy.value === 'escolaridade') key = v.escolaridade
    else if (groupBy.value === 'fonte') key = v.fonte
    else if (groupBy.value === 'especialidade') key = v.especialidade
    else key = v.aceitaSemExp ? 'Aceita sem experiência' : 'Exige experiência CTPS'

    const cur = map.get(key) || { perfis: 0, postos: 0, salSum: 0, salCount: 0 }
    cur.perfis += 1
    cur.postos += v.qtdVagas
    if (v.salario !== null) {
      cur.salSum += v.salario
      cur.salCount += 1
    }
    map.set(key, cur)
  }

  const raw = Array.from(map.entries()).map(([label, s]) => {
    const avgSal = s.salCount ? Math.round(s.salSum / s.salCount) : 0
    const value = metric.value === 'perfis' ? s.perfis : metric.value === 'postos' ? s.postos : avgSal
    return { label, perfis: s.perfis, postos: s.postos, avgSal, salCount: s.salCount, value }
  })

  raw.sort((a, b) => b.value - a.value)
  const top = raw.slice(0, 8)
  const totalVal = top.reduce((acc, r) => acc + r.value, 0) || 1

  return top.map((r, i) => ({
    ...r,
    pct: Math.round((r.value / totalVal) * 1000) / 10,
    color:
      groupBy.value === 'experiencia'
        ? r.label.includes('Exige')
          ? '#dc2626'
          : '#0d9488'
        : palette[i % palette.length],
  }))
})

const maxBarVal = computed(() => Math.max(...grouped.value.map((g) => g.value), 1))

// SVG Donut arc generator
const donutSlices = computed(() => {
  const data = grouped.value.filter((g) => g.value > 0)
  const total = data.reduce((acc, g) => acc + g.value, 0) || 1
  const cx = 105
  const cy = 102
  const rOuter = 86
  const rInner = 48
  let angle = -Math.PI / 2

  return data.map((g) => {
    const sweep = (g.value / total) * Math.PI * 2
    // Avoid full-circle degenerate arc
    const safeSweep = sweep >= Math.PI * 1.999 ? Math.PI * 1.998 : sweep
    const x1 = cx + rOuter * Math.cos(angle)
    const y1 = cy + rOuter * Math.sin(angle)
    const x2 = cx + rOuter * Math.cos(angle + safeSweep)
    const y2 = cy + rOuter * Math.sin(angle + safeSweep)
    const xi1 = cx + rInner * Math.cos(angle + safeSweep)
    const yi1 = cy + rInner * Math.sin(angle + safeSweep)
    const xi2 = cx + rInner * Math.cos(angle)
    const yi2 = cy + rInner * Math.sin(angle)
    const largeArc = safeSweep > Math.PI ? 1 : 0

    const d = [
      `M ${x1.toFixed(2)} ${y1.toFixed(2)}`,
      `A ${rOuter} ${rOuter} 0 ${largeArc} 1 ${x2.toFixed(2)} ${y2.toFixed(2)}`,
      `L ${xi1.toFixed(2)} ${yi1.toFixed(2)}`,
      `A ${rInner} ${rInner} 0 ${largeArc} 0 ${xi2.toFixed(2)} ${yi2.toFixed(2)}`,
      'Z',
    ].join(' ')

    angle += sweep
    return { ...g, d }
  })
})

const activeHover = computed(() => donutSlices.value.find((s) => s.label === hoveredSlice.value) || null)

const toggleSort = (col: 'salario' | 'qtd') => {
  if (sortBy.value === col) {
    sortDir.value = sortDir.value === 'desc' ? 'asc' : 'desc'
  } else {
    sortBy.value = col
    sortDir.value = 'desc'
  }
}

const resetFilters = () => {
  fonte.value = 'Todas'
  setor.value = 'Todos'
  escolaridade.value = 'Todas'
  expFiltro.value = 'todas'
  busca.value = ''
}
</script>

<template>
  <div class="bg-white border border-slate-200 rounded-xl shadow-sm p-2.5 flex flex-col gap-2" @click.stop @keydown.stop>
    <!-- Row 1: Filters -->
    <div class="grid grid-cols-12 gap-1.5 items-end pb-1.5 border-b border-slate-200">
      <div class="col-span-2 flex flex-col gap-0.5">
        <label class="text-[9.5px] font-bold uppercase text-slate-500">Fonte</label>
        <select
          v-model="fonte"
          class="bg-slate-50 border border-slate-300 rounded-md px-1.5 py-1 text-[10.5px] font-semibold text-slate-800 outline-none focus:border-[#0f2942]"
        >
          <option v-for="f in fontes" :key="f" :value="f">{{ f }}</option>
        </select>
      </div>

      <div class="col-span-2 flex flex-col gap-0.5">
        <label class="text-[9.5px] font-bold uppercase text-slate-500">Setor</label>
        <select
          v-model="setor"
          class="bg-slate-50 border border-slate-300 rounded-md px-1.5 py-1 text-[10.5px] font-semibold text-slate-800 outline-none focus:border-[#0f2942]"
        >
          <option v-for="s in setores" :key="s" :value="s">{{ s }}</option>
        </select>
      </div>

      <div class="col-span-2 flex flex-col gap-0.5">
        <label class="text-[9.5px] font-bold uppercase text-slate-500">Escolaridade</label>
        <select
          v-model="escolaridade"
          class="bg-slate-50 border border-slate-300 rounded-md px-1.5 py-1 text-[10.5px] font-semibold text-slate-800 outline-none focus:border-[#0f2942]"
        >
          <option v-for="e in escolaridades" :key="e" :value="e">{{ e }}</option>
        </select>
      </div>

      <div class="col-span-3 flex flex-col gap-0.5">
        <label class="text-[9.5px] font-bold uppercase text-slate-500">Experiência</label>
        <div class="flex rounded-md overflow-hidden border border-slate-300">
          <button
            @click="expFiltro = 'todas'"
            class="flex-1 py-1 text-[10px] font-bold cursor-pointer"
            :class="expFiltro === 'todas' ? 'bg-[#0f2942] text-white' : 'bg-slate-50 text-slate-600 hover:bg-slate-100'"
          >
            Todas
          </button>
          <button
            @click="expFiltro = 'sem'"
            class="flex-1 py-1 text-[10px] font-bold cursor-pointer border-x border-slate-300"
            :class="expFiltro === 'sem' ? 'bg-[#0d9488] text-white' : 'bg-slate-50 text-slate-600 hover:bg-slate-100'"
          >
            Sem exp.
          </button>
          <button
            @click="expFiltro = 'com'"
            class="flex-1 py-1 text-[10px] font-bold cursor-pointer"
            :class="expFiltro === 'com' ? 'bg-[#dc2626] text-white' : 'bg-slate-50 text-slate-600 hover:bg-slate-100'"
          >
            Exige CTPS
          </button>
        </div>
      </div>

      <div class="col-span-3 flex flex-col gap-0.5">
        <label class="text-[9.5px] font-bold uppercase text-slate-500">Buscar cargo / skill</label>
        <div class="flex gap-1">
          <input
            v-model="busca"
            type="text"
            placeholder="Ex: Enferm, CNH, Excel..."
            class="w-full bg-slate-50 border border-slate-300 rounded-md px-2 py-1 text-[10.5px] text-slate-800 outline-none focus:border-[#0f2942]"
          />
          <button
            @click="resetFilters"
            class="px-1.5 py-1 rounded-md bg-slate-100 hover:bg-slate-200 text-slate-600 text-[10px] font-bold border border-slate-300 cursor-pointer shrink-0"
          >
            Limpar
          </button>
        </div>
      </div>
    </div>

    <!-- Row 2: Live KPIs + View Mode Switcher (Tabela | Barras | Pizza) -->
    <div class="flex items-center justify-between gap-2 bg-slate-50 border border-slate-200 rounded-lg px-2.5 py-1.5">
      <div class="flex items-center gap-3 text-[10.5px]">
        <span>
          <strong class="text-[#0f2942]">{{ filtered.length }}</strong>
          <span class="text-slate-500"> perfis (</span><strong class="text-[#0f2942]">{{ totalPostos.toLocaleString('pt-BR') }}</strong><span class="text-slate-500"> postos)</span>
        </span>
        <span>
          Média: <strong class="text-[#0d9488]">{{ avgSalary ? `R$ ${avgSalary.toLocaleString('pt-BR')}` : 'N/D' }}</strong>
        </span>
        <span>
          Exigem exp.: <strong :class="pctExigeExp >= 50 ? 'text-[#dc2626]' : 'text-[#0d9488]'">{{ pctExigeExp }}%</strong>
        </span>
      </div>

      <!-- Segmented View Toggle -->
      <div class="flex items-center gap-1.5 shrink-0">
        <div class="flex rounded-lg overflow-hidden border border-slate-300 bg-white">
          <button
            @click="viewMode = 'table'"
            class="px-2.5 py-1 text-[10.5px] font-bold cursor-pointer transition-colors"
            :class="viewMode === 'table' ? 'bg-[#0f2942] text-white' : 'text-slate-600 hover:bg-slate-100'"
          >
            Tabela
          </button>
          <button
            @click="viewMode = 'bars'"
            class="px-2.5 py-1 text-[10.5px] font-bold cursor-pointer transition-colors border-x border-slate-300"
            :class="viewMode === 'bars' ? 'bg-[#0f2942] text-white' : 'text-slate-600 hover:bg-slate-100'"
          >
            Barras
          </button>
          <button
            @click="viewMode = 'pie'; if (metric === 'salario') metric = 'perfis'"
            class="px-2.5 py-1 text-[10.5px] font-bold cursor-pointer transition-colors"
            :class="viewMode === 'pie' ? 'bg-[#0f2942] text-white' : 'text-slate-600 hover:bg-slate-100'"
          >
            Pizza
          </button>
        </div>
      </div>
    </div>

    <!-- VIEW 1: TABLE -->
    <div v-if="viewMode === 'table'" class="max-h-[235px] overflow-y-auto border border-slate-200 rounded-lg">
      <table class="!text-[10.5px] w-full">
        <thead class="sticky top-0 z-10">
          <tr>
            <th class="!py-1.5 !px-2" style="width: 26%">Cargo &amp; Requisitos</th>
            <th class="!py-1.5 !px-2" style="width: 11%">Fonte</th>
            <th class="!py-1.5 !px-2" style="width: 13%">Setor</th>
            <th class="!py-1.5 !px-2" style="width: 14%">Especialidade</th>
            <th class="!py-1.5 !px-2" style="width: 9%">Escol.</th>
            <th class="!py-1.5 !px-2" style="width: 11%">Experiência</th>
            <th class="!py-1.5 !px-1.5 text-center cursor-pointer hover:underline" style="width: 5%" @click="toggleSort('qtd')">
              Qtd{{ sortBy === 'qtd' ? (sortDir === 'desc' ? '↓' : '↑') : '' }}
            </th>
            <th class="!py-1.5 !px-2 text-right cursor-pointer hover:underline" style="width: 11%" @click="toggleSort('salario')">
              Salário{{ sortBy === 'salario' ? (sortDir === 'desc' ? '↓' : '↑') : '' }}
            </th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="v in filtered" :key="v.id" class="hover:bg-sky-50/70 transition-colors">
            <td class="!py-1 !px-2">
              <div class="font-bold text-[#0f2942] leading-tight">{{ v.cargo }}</div>
              <div class="text-[9px] text-slate-500 leading-tight">{{ v.skills }}</div>
            </td>
            <td class="!py-1 !px-2">
              <span
                class="inline-block px-1.5 py-0.5 rounded text-[9px] font-bold whitespace-nowrap"
                :class="v.fonte === 'SineBahia' ? 'bg-sky-100 text-sky-800' : 'bg-teal-100 text-teal-800'"
              >
                {{ v.fonte === 'SIMM Salvador' ? 'SIMM' : 'SineBahia' }}
              </span>
            </td>
            <td class="!py-1 !px-2 font-medium text-slate-700">{{ v.setor }}</td>
            <td class="!py-1 !px-2 text-slate-600">{{ v.especialidade }}</td>
            <td class="!py-1 !px-2 font-medium text-slate-700">{{ v.escolaridade }}</td>
            <td class="!py-1 !px-2">
              <span
                class="inline-block px-1.5 py-0.5 rounded text-[9px] font-bold whitespace-nowrap"
                :class="v.aceitaSemExp ? 'bg-emerald-100 text-emerald-800' : 'bg-red-100 text-red-800'"
              >
                {{ v.experiencia }}
              </span>
            </td>
            <td class="!py-1 !px-1.5 text-center font-bold text-slate-700">{{ v.qtdVagas }}</td>
            <td class="!py-1 !px-2 text-right font-extrabold text-[#0f2942] whitespace-nowrap">{{ v.faixaSalarial }}</td>
          </tr>
          <tr v-if="!filtered.length">
            <td colspan="8" class="text-center py-6 text-slate-500 font-medium">
              Nenhuma vaga encontrada com os filtros atuais. Clique em "Limpar".
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- VIEW 2: BARRAS (Pure Vector SVG) -->
    <div v-else-if="viewMode === 'bars'" class="border border-slate-200 rounded-lg px-3 py-2 flex flex-col gap-1.5">
      <div class="flex items-center justify-between">
        <div class="flex items-center gap-1 text-[10px]">
          <span class="font-bold text-slate-500 uppercase mr-1">Agrupar:</span>
          <button
            v-for="opt in [
              { k: 'setor', l: 'Setor' },
              { k: 'escolaridade', l: 'Escolaridade' },
              { k: 'experiencia', l: 'Experiência' },
              { k: 'especialidade', l: 'Especialidade' },
              { k: 'fonte', l: 'Fonte' },
            ]"
            :key="opt.k"
            @click="groupBy = opt.k as GroupKey"
            class="px-2 py-0.5 rounded-full font-bold cursor-pointer border"
            :class="groupBy === opt.k ? 'bg-[#0f2942] text-white border-[#0f2942]' : 'bg-slate-50 text-slate-600 border-slate-200'"
          >
            {{ opt.l }}
          </button>
        </div>

        <div class="flex items-center gap-1 text-[10px]">
          <span class="font-bold text-slate-500 uppercase mr-0.5">Métrica:</span>
          <button
            v-for="m in [
              { k: 'perfis', l: 'Perfis' },
              { k: 'postos', l: 'Postos' },
              { k: 'salario', l: 'Salário Médio' },
            ]"
            :key="m.k"
            @click="metric = m.k as MetricKey"
            class="px-2 py-0.5 rounded-full font-bold cursor-pointer border"
            :class="metric === m.k ? 'bg-[#0d9488] text-white border-[#0d9488]' : 'bg-slate-50 text-slate-600 border-slate-200'"
          >
            {{ m.l }}
          </button>
        </div>
      </div>

      <svg v-if="grouped.length" viewBox="0 0 860 198" class="w-full h-[196px]">
        <g
          v-for="(g, i) in grouped"
          :key="g.label"
          :transform="`translate(0, ${i * (192 / Math.max(grouped.length, 4)) + 4})`"
        >
          <text x="4" y="15" fill="#0f2942" style="font-size: 11px; font-weight: 700">
            {{ g.label.length > 23 ? g.label.slice(0, 22) + '…' : g.label }}
          </text>
          <rect x="172" y="4" width="490" height="16" rx="4" fill="#f1f5f9" />
          <rect
            x="172"
            y="4"
            :width="Math.max((g.value / maxBarVal) * 490, 8)"
            height="16"
            rx="4"
            :fill="g.color"
          />
          <text
            :x="180 + Math.max((g.value / maxBarVal) * 490, 8)"
            y="16"
            fill="#0f2942"
            style="font-size: 10.5px; font-weight: 800"
          >
            {{
              metric === 'salario'
                ? (g.avgSal ? `R$ ${g.avgSal.toLocaleString('pt-BR')}` : 'N/D')
                : `${g.value.toLocaleString('pt-BR')} (${g.pct}%)`
            }}
          </text>
          <text
            v-if="metric !== 'salario'"
            x="854"
            y="16"
            text-anchor="end"
            fill="#64748b"
            style="font-size: 10px; font-weight: 600"
          >
            {{ g.avgSal ? `Média R$ ${g.avgSal.toLocaleString('pt-BR')}` : 'A combinar' }}
          </text>
        </g>
      </svg>
      <div v-else class="py-12 text-center text-xs text-slate-500">Sem dados para os filtros selecionados.</div>
    </div>

    <!-- VIEW 3: PIZZA / DONUT (Pure Vector SVG) -->
    <div v-else class="border border-slate-200 rounded-lg px-3 py-2 flex flex-col gap-1.5">
      <div class="flex items-center justify-between">
        <div class="flex items-center gap-1 text-[10px]">
          <span class="font-bold text-slate-500 uppercase mr-1">Fatiar por:</span>
          <button
            v-for="opt in [
              { k: 'setor', l: 'Setor' },
              { k: 'escolaridade', l: 'Escolaridade' },
              { k: 'experiencia', l: 'Experiência' },
              { k: 'fonte', l: 'Fonte' },
              { k: 'especialidade', l: 'Especialidade' },
            ]"
            :key="opt.k"
            @click="groupBy = opt.k as GroupKey"
            class="px-2 py-0.5 rounded-full font-bold cursor-pointer border"
            :class="groupBy === opt.k ? 'bg-[#0f2942] text-white border-[#0f2942]' : 'bg-slate-50 text-slate-600 border-slate-200'"
          >
            {{ opt.l }}
          </button>
        </div>

        <div class="flex items-center gap-1 text-[10px]">
          <span class="font-bold text-slate-500 uppercase mr-0.5">Base:</span>
          <button
            @click="metric = 'perfis'"
            class="px-2 py-0.5 rounded-full font-bold cursor-pointer border"
            :class="metric !== 'postos' ? 'bg-[#0d9488] text-white border-[#0d9488]' : 'bg-slate-50 text-slate-600 border-slate-200'"
          >
            Perfis
          </button>
          <button
            @click="metric = 'postos'"
            class="px-2 py-0.5 rounded-full font-bold cursor-pointer border"
            :class="metric === 'postos' ? 'bg-[#0d9488] text-white border-[#0d9488]' : 'bg-slate-50 text-slate-600 border-slate-200'"
          >
            Postos Abertos
          </button>
        </div>
      </div>

      <div v-if="donutSlices.length" class="grid grid-cols-12 gap-3 items-center h-[196px]">
        <div class="col-span-4 flex justify-center">
          <svg viewBox="0 0 210 204" class="w-[196px] h-[192px]">
            <g v-for="s in donutSlices" :key="s.label">
              <path
                :d="s.d"
                :fill="s.color"
                stroke="#ffffff"
                stroke-width="2"
                class="cursor-pointer transition-opacity"
                :opacity="hoveredSlice && hoveredSlice !== s.label ? 0.4 : 1"
                @mouseenter="hoveredSlice = s.label"
                @mouseleave="hoveredSlice = null"
              />
            </g>
            <!-- Center readout -->
            <text x="105" y="96" text-anchor="middle" fill="#0f2942" style="font-size: 18px; font-weight: 900">
              {{
                activeHover
                  ? `${activeHover.pct}%`
                  : (metric === 'postos' ? totalPostos.toLocaleString('pt-BR') : filtered.length)
              }}
            </text>
            <text x="105" y="113" text-anchor="middle" fill="#64748b" style="font-size: 9.5px; font-weight: 700">
              {{
                activeHover
                  ? (activeHover.label.length > 15 ? activeHover.label.slice(0, 14) + '…' : activeHover.label)
                  : (metric === 'postos' ? 'postos abertos' : 'perfis filtrados')
              }}
            </text>
          </svg>
        </div>

        <div class="col-span-8 flex flex-col gap-1.5 pr-2">
          <div
            v-for="g in grouped"
            :key="g.label"
            @mouseenter="hoveredSlice = g.label"
            @mouseleave="hoveredSlice = null"
            class="flex items-center justify-between px-2 py-1 rounded-md border transition-colors cursor-default"
            :class="hoveredSlice === g.label ? 'bg-slate-100 border-slate-300' : 'bg-slate-50/60 border-transparent'"
          >
            <div class="flex items-center gap-2 min-w-0">
              <span class="w-2.5 h-2.5 rounded-sm shrink-0" :style="{ background: g.color }" />
              <span class="text-[11px] font-bold text-[#0f2942] truncate">{{ g.label }}</span>
            </div>
            <div class="flex items-center gap-3 text-[10.5px] shrink-0">
              <span class="font-extrabold text-[#0f2942]">{{ g.value.toLocaleString('pt-BR') }}</span>
              <span class="w-11 text-right font-bold text-slate-600">{{ g.pct }}%</span>
              <span class="w-24 text-right text-[10px] text-slate-500">
                {{ g.avgSal ? `R$ ${g.avgSal.toLocaleString('pt-BR')}` : 'A combinar' }}
              </span>
            </div>
          </div>
        </div>
      </div>
      <div v-else class="py-12 text-center text-xs text-slate-500">Sem dados para os filtros selecionados.</div>
    </div>
  </div>
</template>
