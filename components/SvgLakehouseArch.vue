<template>
  <div class="bg-white border border-slate-200 rounded-xl px-3.5 py-2.5 shadow-sm">
    <svg viewBox="0 0 900 186" class="w-full h-[176px]">
      <defs>
        <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748b" />
        </marker>
      </defs>

      <!-- Zone 1: Sources -->
      <rect x="4" y="6" width="194" height="82" rx="8" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2" />
      <text x="14" y="23" fill="#0369a1" style="font-size: 10.2px; font-weight: 800">ESTRUTURADOS COLETADOS</text>
      <text x="14" y="39" fill="#1e293b" style="font-size: 9.4px">• API SIDRA v3 (7 tabelas IBGE)</text>
      <text x="14" y="53" fill="#1e293b" style="font-size: 9.4px">• Novo CAGED &amp; RAIS (2021–26)</text>
      <text x="14" y="67" fill="#1e293b" style="font-size: 9.4px">• Balanços SIMM Salvador</text>
      <text x="14" y="80" fill="#64748b" style="font-size: 8.5px; font-weight: 600">JSON · APIs REST · Tabelas</text>

      <rect x="4" y="96" width="194" height="84" rx="8" fill="#fffbeb" stroke="#fde68a" stroke-width="1.2" />
      <text x="14" y="113" fill="#b45309" style="font-size: 10.2px; font-weight: 800">NÃO ESTRUTURADOS COLETADOS</text>
      <text x="14" y="129" fill="#1e293b" style="font-size: 9.4px">• Boletins HTML SIMM (WP API)</text>
      <text x="14" y="143" fill="#1e293b" style="font-size: 9.4px">• Textos livres SineBahia (SSA)</text>
      <text x="14" y="157" fill="#1e293b" style="font-size: 9.4px">• Notas técnicas IBGE &amp; SEI-BA</text>
      <text x="14" y="171" fill="#64748b" style="font-size: 8.5px; font-weight: 600">HTML · Texto Livre · Relatórios</text>

      <!-- Arrows to Data Lake -->
      <line x1="198" y1="47" x2="232" y2="70" stroke="#64748b" stroke-width="1.8" marker-end="url(#arr)" />
      <line x1="198" y1="138" x2="232" y2="114" stroke="#64748b" stroke-width="1.8" marker-end="url(#arr)" />

      <!-- Zone 2: Data Lake -->
      <rect x="236" y="6" width="252" height="174" rx="10" fill="#f0fdfa" stroke="#5eead4" stroke-width="1.6" />
      <text x="248" y="24" fill="#0f766e" style="font-size: 10.5px; font-weight: 800">DATA LAKE APLICADO (Bronze → Silver)</text>
      <text x="248" y="37" fill="#475569" style="font-size: 8.8px; font-weight: 600">Schema-on-Read · Ingestão e curadoria em Python</text>

      <rect x="248" y="46" width="108" height="122" rx="7" fill="#ffffff" stroke="#cbd5e1" />
      <rect x="248" y="46" width="108" height="22" rx="7" fill="#b45309" />
      <text x="302" y="61" text-anchor="middle" fill="#ffffff" style="font-size: 10px; font-weight: 800">BRONZE (Raw)</text>
      <text x="256" y="83" fill="#334155" style="font-size: 9px">• JSONs brutos IBGE</text>
      <text x="256" y="98" fill="#334155" style="font-size: 9px">• 804 vagas brutas</text>
      <text x="256" y="113" fill="#334155" style="font-size: 9px">• Metadados &amp; URLs</text>
      <text x="256" y="128" fill="#334155" style="font-size: 9px">• Base reprocessável</text>
      <text x="256" y="152" fill="#b45309" style="font-size: 8.5px; font-weight: 700">Zero PII coletado</text>

      <line x1="356" y1="107" x2="369" y2="107" stroke="#0d9488" stroke-width="1.8" marker-end="url(#arr)" />

      <rect x="372" y="46" width="108" height="122" rx="7" fill="#ffffff" stroke="#cbd5e1" />
      <rect x="372" y="46" width="108" height="22" rx="7" fill="#475569" />
      <text x="426" y="61" text-anchor="middle" fill="#ffffff" style="font-size: 10px; font-weight: 800">SILVER (Curated)</text>
      <text x="380" y="83" fill="#334155" style="font-size: 9px">• Filtro estrito SSA</text>
      <text x="380" y="98" fill="#334155" style="font-size: 9px">• Dedup 804 → 270</text>
      <text x="380" y="113" fill="#334155" style="font-size: 9px">• Regex/NLP cargos</text>
      <text x="380" y="128" fill="#334155" style="font-size: 9px">• 28 skills extraídas</text>
      <text x="380" y="152" fill="#dc2626" style="font-size: 8.5px; font-weight: 700">Dados anonimizados</text>

      <!-- Arrow to DW -->
      <line x1="488" y1="93" x2="520" y2="93" stroke="#0f2942" stroke-width="2" marker-end="url(#arr)" />

      <!-- Zone 3: Data Warehouse -->
      <rect x="524" y="6" width="212" height="174" rx="10" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.6" />
      <text x="536" y="24" fill="#0f2942" style="font-size: 10.5px; font-weight: 800">DATA WAREHOUSE (Camada Gold)</text>
      <text x="536" y="37" fill="#475569" style="font-size: 8.8px; font-weight: 600">Schema-on-Write · 11 CSVs Star Schema</text>

      <rect x="536" y="46" width="188" height="58" rx="6" fill="#0f2942" />
      <text x="546" y="62" fill="#5eead4" style="font-size: 9.5px; font-weight: 800">4 TABELAS FATO GERADAS</text>
      <text x="546" y="76" fill="#ffffff" style="font-size: 8.8px">• fato_pnad (414) · fato_caged (17)</text>
      <text x="546" y="90" fill="#ffffff" style="font-size: 8.8px">• fato_simm (5) · fato_vagas_nlp (321)</text>

      <rect x="536" y="112" width="188" height="56" rx="6" fill="#ffffff" stroke="#93c5fd" />
      <text x="546" y="127" fill="#0f2942" style="font-size: 9.5px; font-weight: 800">7 DIMENSÕES CONFORMADAS</text>
      <text x="546" y="141" fill="#334155" style="font-size: 8.8px">• tempo · territorio · faixa_etaria · setor</text>
      <text x="546" y="155" fill="#334155" style="font-size: 8.8px">• ocupacao (232) · perfil · skills (28)</text>

      <!-- Arrow to Consumption -->
      <line x1="736" y1="62" x2="762" y2="54" stroke="#0f2942" stroke-width="1.8" marker-end="url(#arr)" />
      <line x1="736" y1="126" x2="762" y2="134" stroke="#0d9488" stroke-width="1.8" marker-end="url(#arr)" />

      <!-- Zone 4: Consumption -->
      <rect x="766" y="16" width="130" height="72" rx="8" fill="#0f2942" />
      <text x="777" y="36" fill="#fcd34d" style="font-size: 10px; font-weight: 800">VISUALIZAÇÃO LIVE</text>
      <text x="777" y="52" fill="#e2e8f0" style="font-size: 8.8px">Gráficos SVG Vetoriais</text>
      <text x="777" y="66" fill="#e2e8f0" style="font-size: 8.8px">Tabela · Barras · Pizza</text>
      <text x="777" y="79" fill="#5eead4" style="font-size: 8.2px; font-weight: 600">Painel Interativo Vue 3</text>

      <rect x="766" y="98" width="130" height="72" rx="8" fill="#0d9488" />
      <text x="777" y="118" fill="#ffffff" style="font-size: 10px; font-weight: 800">BASE P/ BI &amp; IA</text>
      <text x="777" y="134" fill="#f0fdfa" style="font-size: 8.8px">CSVs prontos (UTF-8)</text>
      <text x="777" y="148" fill="#f0fdfa" style="font-size: 8.8px">Power BI / Excel / SQL</text>
      <text x="777" y="161" fill="#fef3c7" style="font-size: 8.2px; font-weight: 600">Chaves sk_* integradas</text>
    </svg>
  </div>
</template>
