<template>
  <div class="bg-white border border-slate-200 rounded-xl p-2 shadow-sm">
    <!-- 5-stage horizontal flow: O que FOI executado neste projeto -->
    <div class="grid items-stretch gap-1" style="grid-template-columns: 0.85fr 14px 1.08fr 14px 1.12fr 14px 1.08fr 14px 1.05fr">
      <!-- 1. Extração (simples) -->
      <div class="rounded-lg border border-[#0f2942]/40 bg-slate-50 flex flex-col overflow-hidden">
        <div class="bg-[#0f2942] text-white text-center py-1 text-[10px] font-extrabold tracking-wide">
          1. EXTRAÇÃO
        </div>
        <ul class="p-2 flex flex-col gap-1 !list-none !m-0">
          <li class="!text-[10px] !leading-[1.3] !text-slate-700">• API SIDRA v3 (IBGE)</li>
          <li class="!text-[10px] !leading-[1.3] !text-slate-700">• API WP SIMM Salvador</li>
          <li class="!text-[10px] !leading-[1.3] !text-slate-700">• Boletins SineBahia</li>
          <li class="!text-[10px] !leading-[1.3] !text-slate-700">• Séries CAGED e RAIS</li>
        </ul>
      </div>

      <div class="flex items-center justify-center text-slate-400 font-bold text-sm">→</div>

      <!-- 2. Quality Gates -->
      <div class="rounded-lg border border-[#0284c7]/50 bg-sky-50/40 flex flex-col overflow-hidden">
        <div class="bg-[#0284c7] text-white text-center py-1 text-[10px] font-extrabold tracking-wide">
          2. QUALITY GATES
        </div>
        <ul class="p-2 flex flex-col gap-1 !list-none !m-0">
          <li class="!text-[9.8px] !leading-[1.28] !text-slate-700">• <strong>Filtro geográfico:</strong> descartou interior/RMS e MG, mantendo só Salvador (<code>2927408</code>).</li>
          <li class="!text-[9.8px] !leading-[1.28] !text-slate-700">• <strong>Check aritmético:</strong> separou admissões da Bahia do saldo municipal.</li>
          <li class="!text-[9.8px] !leading-[1.28] !text-slate-700">• <strong>Integridade:</strong> validou faixas salariais (R$ 500–20k) e lacunas oficiais.</li>
        </ul>
      </div>

      <div class="flex items-center justify-center text-slate-400 font-bold text-sm">→</div>

      <!-- 3. Higienização -->
      <div class="rounded-lg border border-[#0d9488]/50 bg-teal-50/40 flex flex-col overflow-hidden">
        <div class="bg-[#0d9488] text-white text-center py-1 text-[10px] font-extrabold tracking-wide">
          3. HIGIENIZAÇÃO
        </div>
        <ul class="p-2 flex flex-col gap-1 !list-none !m-0">
          <li class="!text-[9.8px] !leading-[1.28] !text-slate-700">• <strong>Deduplicação:</strong> reduziu 804 vagas brutas a 270 perfis únicos (1.636 postos).</li>
          <li class="!text-[9.8px] !leading-[1.28] !text-slate-700">• <strong>Parsing NLP/Regex:</strong> classificou setor pelo cargo e extraiu 28 <em>skills</em>.</li>
          <li class="!text-[9.8px] !leading-[1.28] !text-slate-700">• <strong>Nulos e moeda:</strong> converteu "A combinar" em <code>null</code> e usou renda real (IPCA).</li>
        </ul>
      </div>

      <div class="flex items-center justify-center text-red-500 font-bold text-sm">→</div>

      <!-- 4. Privacy Gate -->
      <div class="rounded-lg border-2 border-[#dc2626]/70 bg-red-50/50 flex flex-col overflow-hidden">
        <div class="bg-[#dc2626] text-white text-center py-1 text-[10px] font-extrabold tracking-wide">
          4. PRIVACY GATE
        </div>
        <ul class="p-2 flex flex-col gap-1 !list-none !m-0">
          <li class="!text-[9.8px] !leading-[1.28] !text-red-950">• <strong>Zero PII coletado:</strong> nenhum CPF, nome ou telefone foi ingerido nos scripts.</li>
          <li class="!text-[9.8px] !leading-[1.28] !text-red-950">• <strong>Agregação oficial:</strong> indicadores IBGE/CAGED/SIMM tratados por faixa etária.</li>
          <li class="!text-[9.8px] !leading-[1.28] !text-red-950">• <strong>Recorte seguro:</strong> território modelado em 10 Prefeituras-Bairro (sem CEP).</li>
        </ul>
      </div>

      <div class="flex items-center justify-center text-[#0f2942] font-bold text-sm">→</div>

      <!-- 5. Carga Gold -->
      <div class="rounded-lg border border-[#0f2942]/50 bg-blue-50/40 flex flex-col overflow-hidden">
        <div class="bg-[#0f2942] text-white text-center py-1 text-[10px] font-extrabold tracking-wide">
          5. CARGA GOLD
        </div>
        <ul class="p-2 flex flex-col gap-1 !list-none !m-0">
          <li class="!text-[9.8px] !leading-[1.28] !text-slate-700">• <strong>Star Schema em CSV:</strong> geradas 7 dimensões e 4 tabelas fato com chaves <code>sk_*</code>.</li>
          <li class="!text-[9.8px] !leading-[1.28] !text-slate-700">• <strong>Compilação tipada:</strong> gerados <code>presentation_data.ts</code> e <code>vagas_data.ts</code>.</li>
          <li class="!text-[9.8px] !leading-[1.28] !text-slate-700">• <strong>Reprodutibilidade:</strong> todo o fluxo versionado em scripts Python auditáveis.</li>
        </ul>
      </div>
    </div>
  </div>
</template>
