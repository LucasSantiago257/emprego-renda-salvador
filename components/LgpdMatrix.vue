<script setup lang="ts">
import { ref } from 'vue'

interface LgpdRow {
  artigo: string
  tema: string
  aplicacao: string
  excertoTitulo: string
  excerto: string
}

const rows: LgpdRow[] = [
  {
    artigo: 'Art. 6º',
    tema: 'Princípios',
    aplicacao: 'Coletamos apenas variáveis públicas mínimas para o diagnóstico, sem nenhum uso discriminatório.',
    excertoTitulo: 'Lei nº 13.709/2018 — Art. 6º (Incisos I, III e IX)',
    excerto:
      '“As atividades de tratamento de dados pessoais deverão observar a boa-fé e os seguintes princípios: I – finalidade (propósitos legítimos e específicos); III – necessidade (limitação ao mínimo necessário); IX – não discriminação: impossibilidade de realização do tratamento para fins discriminatórios ilícitos ou abusivos.”',
  },
  {
    artigo: 'Art. 7º e 23º',
    tema: 'Bases Legais',
    aplicacao: 'Utilizamos exclusivamente dados públicos oficiais (IBGE, MTE, SIMM e SineBahia) com finalidade acadêmica e pública.',
    excertoTitulo: 'Lei nº 13.709/2018 — Art. 7º, III e Art. 23º',
    excerto:
      '“O tratamento de dados pessoais pela administração pública poderá ser realizado para a execução de políticas públicas previstas em leis e regulamentos (Art. 7º, III), devendo ser informadas as hipóteses em veículos de fácil acesso e indicado um encarregado (Art. 23º, I e III).”',
  },
  {
    artigo: 'Art. 5º II / 11º',
    tema: 'Sensíveis',
    aplicacao: 'Recortes de gênero e raça/cor (IBGE/SIMM) foram usados só em totais agregados para expor desigualdades.',
    excertoTitulo: 'Lei nº 13.709/2018 — Art. 5º, II e Art. 11º, II “b/c”',
    excerto:
      '“Dado pessoal sensível: dado sobre origem racial ou étnica, saúde ou deficiência (Art. 5º, II). Seu tratamento sem consentimento só ocorre quando indispensável à execução de políticas públicas ou estudos por órgão de pesquisa, garantida, sempre que possível, a anonimização (Art. 11º, II).”',
  },
  {
    artigo: 'Art. 12º',
    tema: 'Anonimização',
    aplicacao: 'Operamos 100% sobre séries anonimizadas por faixa etária e município; a dimensão territorial agrupa em 10 Prefeituras-Bairro.',
    excertoTitulo: 'Lei nº 13.709/2018 — Art. 12º, caput e § 1º',
    excerto:
      '“Os dados anonimizados não serão considerados dados pessoais para os fins desta Lei, salvo quando o processo de anonimização ao qual foram submetidos for revertido, utilizando exclusivamente meios próprios, ou quando, com esforços razoáveis, puder ser revertido.”',
  },
  {
    artigo: 'Art. 18º e 20º',
    tema: 'Titulares / IA',
    aplicacao: 'Nenhum indivíduo foi perfilado ou excluído automaticamente; o painel foi construído como apoio à decisão humana.',
    excertoTitulo: 'Lei nº 13.709/2018 — Art. 20º, caput e § 1º',
    excerto:
      '“O titular dos dados tem direito a solicitar a revisão de decisões tomadas unicamente com base em tratamento automatizado de dados pessoais que afetem seus interesses, incluídas as decisões destinadas a definir o seu perfil pessoal ou profissional, mediante informações claras sobre os critérios.”',
  },
  {
    artigo: 'Art. 38º e 46º',
    tema: 'Transparência',
    aplicacao: 'Nenhum dado pessoal (CPF, nome, telefone) foi ingerido ou salvo; todo o ETL está aberto e auditável nos scripts.',
    excertoTitulo: 'Lei nº 13.709/2018 — Art. 38º e Art. 46º',
    excerto:
      '“Os agentes de tratamento devem adotar medidas de segurança, técnicas e administrativas aptas a proteger os dados pessoais de acessos não autorizados e incidentes (Art. 46º), elaborando Relatório de Impacto à Proteção de Dados Pessoais — RIPD (Art. 38º).”',
  },
]

const active = ref<LgpdRow | null>(null)
</script>

<template>
  <div class="bg-white border border-slate-200 rounded-xl p-2.5 shadow-sm flex flex-col justify-between h-full" @click.stop>
    <div>
      <div class="flex items-center justify-between mb-1">
        <span class="text-[11.5px] font-bold text-[#0f2942]">Como aplicamos a LGPD na construção desta base</span>
        <span class="text-[9.5px] font-semibold text-[#0d9488]">Passe o mouse sobre um artigo</span>
      </div>
      <table>
        <thead>
          <tr>
            <th style="width: 26%">Artigo</th>
            <th>O que foi efetivamente aplicado no projeto</th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="r in rows"
            :key="r.artigo"
            class="cursor-pointer transition-colors"
            :class="active?.artigo === r.artigo ? '!bg-sky-100/80' : 'hover:!bg-sky-50'"
            @mouseenter="active = r"
            @mouseleave="active = null"
            @click="active = active?.artigo === r.artigo ? null : r"
          >
            <td>
              <strong class="text-[#0f2942] underline decoration-dotted decoration-[#0d9488] underline-offset-2">{{ r.artigo }}</strong>
              <br />
              <span class="text-[9.5px] text-slate-500">{{ r.tema }}</span>
            </td>
            <td v-html="r.aplicacao" />
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Live Excerpt Preview Box -->
    <div
      class="mt-2 rounded-lg px-2.5 py-2 border transition-all min-h-[66px] flex flex-col justify-center"
      :class="active ? 'bg-[#0f2942] border-[#0f2942] text-white' : 'bg-slate-50 border-slate-200 text-slate-500'"
    >
      <template v-if="active">
        <div class="text-[9.5px] font-bold uppercase tracking-wide text-teal-300 mb-0.5">
          {{ active.excertoTitulo }}
        </div>
        <div class="text-[10px] leading-snug text-slate-100">
          {{ active.excerto }}
        </div>
      </template>
      <template v-else>
        <div class="text-[10.5px] text-center font-medium text-slate-500">
          Passe o mouse (ou clique) em qualquer artigo acima para exibir o excerto oficial da LGPD.
        </div>
      </template>
    </div>
  </div>
</template>
