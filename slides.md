---
theme: default
layout: cover
title: Emprego e Renda em Salvador (BA) — O Desafio da Juventude
info: false
author: Equipe A3 Data Analytics — Salvador (BA)
colorSchema: light
transition: slide-left
canvasWidth: 980
mdc: false
drawings:
  enabled: false
---

<div class="h-full flex flex-col justify-between py-1">
<div class="flex items-center gap-2">
<span class="px-3 py-1 rounded-full text-[0.68rem] font-bold tracking-wider uppercase bg-teal-500/20 text-teal-300 border border-teal-400/30">Observatório de Emprego e Renda · Salvador (BA) · IBGE 2927408</span>
</div>
<div class="my-auto py-3">
<h1 class="!text-[2.45rem] !leading-[1.12] !mb-3.5 font-extrabold tracking-tight text-white">Salvador bate recorde de empregos.<br /><span class="text-amber-300">Por que os jovens seguem fora do mercado formal?</span></h1>
<p class="!text-[0.95rem] !text-slate-200 max-w-2xl leading-relaxed">Análise de 5 anos (2021–2026) integrando <strong>IBGE PNAD Contínua</strong>, <strong>Novo CAGED</strong>, <strong>RAIS</strong> e <strong>SIMM</strong> — da causa estrutural à remediação com <strong>Lakehouse</strong>, <strong>ETL</strong>, <strong>IA Preditiva</strong> e <strong>LGPD</strong>.</p>
</div>
<div class="grid grid-cols-3 gap-3 pt-4 border-t border-white/15">
<div class="bg-white/10 border border-white/15 rounded-xl px-4 py-2.5">
<div class="text-[0.65rem] uppercase tracking-wider text-teal-300 font-bold">Desocupação Geral (3T/26)</div>
<div class="text-2xl font-extrabold text-white mt-0.5">8,1% <span class="text-xs font-semibold text-teal-300">mínima histórica</span></div>
<div class="text-[0.7rem] text-slate-300">Queda de -9,8 p.p. desde o pico de 17,9% (3T/22)</div>
</div>
<div class="bg-red-500/20 border border-red-400/35 rounded-xl px-4 py-2.5">
<div class="text-[0.65rem] uppercase tracking-wider text-red-200 font-bold">Jovens 18–24 Anos (2026*)</div>
<div class="text-2xl font-extrabold text-white mt-0.5">23,3% <span class="text-xs font-semibold text-red-200">desocupação</span></div>
<div class="text-[0.7rem] text-red-100">51,7% na informalidade · renda média R$ 1.762</div>
</div>
<div class="bg-amber-500/15 border border-amber-400/30 rounded-xl px-4 py-2.5">
<div class="text-[0.65rem] uppercase tracking-wider text-amber-200 font-bold">Informalidade Total (3T/26)</div>
<div class="text-2xl font-extrabold text-white mt-0.5">501 mil <span class="text-xs font-semibold text-amber-200">(39,5%)</span></div>
<div class="text-[0.7rem] text-amber-100">Quase 4 em cada 10 ocupados sem proteção CLT</div>
</div>
</div>
</div>

<!--
Notas do apresentador (Slide 1 — Capa):
- Comece pela provocação: Salvador atingiu a menor taxa de desocupação da história (8,1%) e lidera o CAGED no Nordeste — mas 1 em cada 4 jovens de 18 a 24 anos segue sem trabalho e mais de meio milhão de pessoas estão na informalidade.
- Ao longo dos próximos slides, vamos investigar o que explica esse paradoxo, o que acontece se não agirmos e como uma arquitetura moderna de dados + IA + LGPD permite remediar o problema na prática.
-->

---

# O Paradoxo de Salvador: desemprego na mínima, informalidade intacta

<div class="ssa-lead">Entre 2022 e 2026, a desocupação caiu pela metade e o CAGED gerou +169,1 mil vagas CLT — mas a precarização não recuou.</div>

<div class="ssa-body">
<SvgTrendSalvador />
<div class="grid grid-cols-3 gap-2.5">
<div class="ssa-card ssa-card-navy">
<h3>Emprego Formal em Alta</h3>
<p class="mt-0.5"><strong>+143.833 vagas CLT</strong> em 2021–2025 (<strong>+169.141</strong> até Set/26). Estoque passou <strong>707 mil CLT</strong> (828,5 mil na RAIS c/ estatutários).</p>
</div>
<div class="ssa-card ssa-card-teal">
<h3>Subutilização 2,3× Maior</h3>
<p class="mt-0.5"><strong>18,4%</strong> no 3T/2026 (média 20,9% em 2026*): soma desocupados, subocupados por horas insuficientes e desalentados.</p>
</div>
<div class="ssa-card ssa-card-amber">
<h3>Renda Sobe, Informalidade Fica</h3>
<p class="mt-0.5">Renda média real avançou para <strong>R$ 3.476</strong> (+11,9% vs 2022), porém <strong>39,5%</strong> (<strong>501 mil</strong>) seguem sem carteira ou CNPJ.</p>
</div>
</div>
</div>

<div class="ssa-footer">
<span>Fonte: IBGE API SIDRA v3 (PNAD Contínua · Tabelas 4094, 4099 e 5437 · Salvador 2927408) · MTE / Novo CAGED · RAIS · SEI-BA.</span>
<span><SlideCurrentNo /> / <SlidesTotal /></span>
</div>

<!--
Notas do apresentador (Slide 2):
- Passe o mouse sobre o gráfico se quiser mostrar os trimestres exatos ao vivo!
- Destaque a divergência das linhas: a linha vermelha (desocupação) despenca de 17,9% para 8,1%, mas a linha âmbar (informalidade) fica completamente estacionada em torno de 38% a 39,5%.
- Isso prova que o número agregado de desemprego sozinho esconde fragilidades profundas.
-->

---

# A Provocação: os jovens (18–24) concentram 34,5% do desemprego

<div class="ssa-lead">Abrir os dados por faixa etária revela dois extremos vulneráveis escondidos pela média municipal de 8,1%.</div>

<div class="ssa-body">
<SvgAgeGap />
<div class="grid grid-cols-3 gap-2.5">
<div class="ssa-card ssa-card-coral">
<h3>Abismo Juvenil (18–24 anos)</h3>
<p class="mt-0.5">Desocupação de <strong>23,3%</strong> (<strong>3,6×</strong> a taxa dos 40–59 anos), informalidade de <strong>51,7%</strong> e renda real de apenas <strong>R$ 1.762</strong>.</p>
</div>
<div class="ssa-card ssa-card-navy">
<h3>Núcleo Produtivo (25–59 anos)</h3>
<p class="mt-0.5">Respondem por <strong>78%</strong> dos ocupados (988 mil pessoas). Faixa 40–59 alia baixa desocupação (<strong>6,4%</strong>) e renda de <strong>R$ 4.014</strong>.</p>
</div>
<div class="ssa-card ssa-card-amber">
<h3>Curva em "U" na Informalidade</h3>
<p class="mt-0.5">Alta nos jovens (<strong>51,7%</strong>), recua nos adultos (<strong>34,4%</strong>) e volta a disparar nos <strong>60+ (47,6%–50,7%)</strong> por conta própria.</p>
</div>
</div>
</div>

<div class="ssa-footer">
<span>Fonte: IBGE API SIDRA v3 (PNAD Contínua · Tabelas 4094 e 5437 · Salvador 2927408).</span>
<span><SlideCurrentNo /> / <SlidesTotal /></span>
</div>

<!--
Notas do apresentador (Slide 3):
- Aqui está o coração da nossa provocação: jovens de 18 a 24 anos representam só 11% dos ocupados de Salvador, mas respondem por mais de um terço (34,5% — cerca de 41 mil jovens) de todo o desemprego da cidade.
- Além disso, mais da metade dos jovens que conseguem trabalhar (51,7%) está fora da CLT, ganhando menos da metade dos adultos de 40–59 anos.
-->

---

# O que está afastando os jovens do emprego formal em Salvador?

<div class="ssa-lead">Os dados do CAGED, IBGE e SIMM apontam 4 barreiras estruturais que empurram a juventude para fora da carteira assinada.</div>

<div class="ssa-body">
<SvgCagedDrivers />
<div class="grid grid-cols-2 gap-2.5">
<div class="ssa-card ssa-card-coral">
<h3>1. Salário de Entrada Comprimido + Rotatividade</h3>
<p class="mt-0.5">Admissões CLT na Bahia orbitam <strong>R$ 1.980–2.112</strong> (1,3–1,5 SM) em Serviços/Comércio; somado a transporte e escalas rígidas, perde atratividade frente a bicos e plataformas.</p>
</div>
<div class="ssa-card ssa-card-amber">
<h3>2. Barreira da Experiência &amp; Skill-Gap</h3>
<p class="mt-0.5">Vagas do SIMM exigem <strong>3–6 meses de CTPS</strong> e competências técnicas/digitais ausentes no Ensino Médio (onde a informalidade chega a <strong>37,3%</strong> e a renda estaciona em R$ 1.994).</p>
</div>
<div class="ssa-card ssa-card-navy">
<h3>3. Hiperconcentração Setorial (76,4% Serviços)</h3>
<p class="mt-0.5">Serviços e Construção geraram <strong>90,5%</strong> do saldo 2025, com forte sazonalidade (Verão/Carnaval) — ciclos curtos que não consolidam trajetória formal para o primeiro emprego.</p>
</div>
<div class="ssa-card ssa-card-teal">
<h3>4. Desigualdade de Base (Gênero, Raça e Território)</h3>
<p class="mt-0.5">Mulheres ganham <strong>19,7% menos</strong> em Salvador (R$ 3.136 vs. R$ 3.903); <strong>83,9%</strong> dos ocupados e <strong>92%</strong> das colocações do SIMM são pessoas negras — exigindo foco afirmativo.</p>
</div>
</div>
</div>

<div class="ssa-footer">
<span>Fonte: MTE / Novo CAGED 2025 · IBGE API SIDRA v3 (Tabelas 4095, 5436 e 5438) · SEMDEC / SIMM Salvador.</span>
<span><SlideCurrentNo /> / <SlidesTotal /></span>
</div>

<!--
Notas do apresentador (Slide 4):
- Respondemos diretamente à primeira pergunta provocativa: por que os jovens estão se afastando ou ficando de fora do emprego formal?
- Não é "falta de vontade": é uma combinação mensurável de (1) salário inicial baixo em Serviços/Comércio, (2) exigência de experiência prévia + gap de qualificação após o ensino médio, (3) sazonalidade extrema do turismo/comércio e (4) barreiras estruturais de território, gênero e raça.
-->

---

# Na Prática: 270 Perfis Reais do SineBahia e SIMM Salvador

<div class="ssa-lead">Base real extraída dos boletins de Salvador (<strong>1.636 postos abertos</strong>). Filtre e alterne entre <strong>Tabela</strong>, <strong>Barras</strong> e <strong>Pizza</strong> ao vivo.</div>

<div class="ssa-body">
<VagasExplorerTable />
</div>

<div class="ssa-footer">
<span>Fonte: API Oficial SIMM Salvador (salvador.ba.gov.br) e Boletins SineBahia Salvador (out–nov/2026).</span>
<span><SlideCurrentNo /> / <SlidesTotal /></span>
</div>

<!--
Notas do apresentador (Slide 5 — Tabela Dinâmica + Barras + Pizza SineBahia & SIMM):
- INTERAÇÃO AO VIVO! Aqui mostramos 270 perfis únicos reais (somando 1.636 postos abertos) extraídos diretamente dos boletins oficiais do SIMM Salvador e SineBahia via nosso script ETL (`scripts/fetch_vagas_salvador.py`).
- Demonstre os 3 modos no botão superior direito:
  1. Em "Tabela": clique em "Sem exp." e mostre que 78,1% das vagas exigem experiência prévia e que o salário médio despenca de R$ 2.125 para R$ 1.643 (-22,7%).
  2. Em "Barras": alterne a métrica para "Salário Médio" e agrupe por "Escolaridade" ou "Setor".
  3. Em "Pizza": clique em "Experiência" ou "Setor" para mostrar visualmente o peso de Serviços e da barreira de experiência.
-->

---

# E se NÃO remediarmos? O custo da inação até 2030

<div class="ssa-lead">Manter políticas reativas diante de 23,3% de desocupação juvenil e 501 mil informais gera passivos econômicos cumulativos.</div>

<div class="ssa-body">
<SvgInactionProjection />
<div class="grid grid-cols-4 gap-2.5">
<div class="ssa-card ssa-card-coral">
<h3>Efeito Cicatriz</h3>
<p class="mt-0.5">Jovens retidos na informalidade entre 18–24 anos perdem progressão salarial e qualificação acumulada por décadas.</p>
</div>
<div class="ssa-card ssa-card-amber">
<h3>Bomba Previdenciária</h3>
<p class="mt-0.5">Informalidade atual (<strong>39,5%</strong>) + curva em "U" nos 60+ (<strong>47,6%</strong>) ampliam dependência assistencial e corroem arrecadação.</p>
</div>
<div class="ssa-card ssa-card-navy">
<h3>Apagão em Serviços</h3>
<p class="mt-0.5">Serviços e Construção (<strong>90,5%</strong> das vagas) enfrentam falta de mão de obra qualificada enquanto <strong>41 mil jovens</strong> ficam ociosos.</p>
</div>
<div class="ssa-card ssa-card-teal">
<h3>Fuga de Talentos</h3>
<p class="mt-0.5">Sem ponte entre escola, curso técnico e CLT, jovens qualificados migram e periferias perpetuam ciclos de baixa renda.</p>
</div>
</div>
</div>

<div class="ssa-footer">
<span>Fonte: IBGE API SIDRA v3 (PNAD Contínua 2022–3T/2026 · Salvador 2927408) e cenários ilustrativos (2027–2030).</span>
<span><SlideCurrentNo /> / <SlidesTotal /></span>
</div>

<!--
Notas do apresentador (Slide 5):
- Respondemos à segunda provocação: o que acontece se não remediarmos?
- Mesmo com a economia crescendo, sem intervenção dirigida aos jovens de 18–24 anos, a automação e a exigência técnica tendem a ampliar o fosso (cenário inercial vermelho) — gerando efeito cicatriz salarial, pressão previdenciária futura e gargalo de talentos nos próprios setores que mais contratam em Salvador.
-->

---

# A Arquitetura Construída: Lakehouse (Data Lake + Data Warehouse)

<div class="ssa-lead">Para gerar os dados desta apresentação, integramos séries estruturadas (IBGE/CAGED) a textos livres de vagas (SIMM/SineBahia) em 3 camadas.</div>

<div class="ssa-body">
<SvgLakehouseArch />
<div class="grid grid-cols-12 gap-2.5 items-stretch">
<div class="col-span-8 bg-white border border-slate-200 rounded-xl p-2 shadow-sm">
<table>
<thead>
<tr>
<th style="width:18%">Dimensão</th>
<th style="width:41%">Data Lake (Bronze e Silver aplicadas)</th>
<th style="width:41%">Data Warehouse (Gold aplicada)</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>Esquema</strong></td>
<td><em>Schema-on-Read</em> — JSONs e HTMLs brutos preservados</td>
<td><em>Schema-on-Write</em> — Star Schema validado (11 CSVs)</td>
</tr>
<tr>
<td><strong>O que entrou</strong></td>
<td>API SIDRA + <strong>804 textos brutos</strong> de vagas SIMM/SineBahia</td>
<td><strong>4 tabelas fato</strong> e <strong>7 dimensões</strong> limpas com chaves <code>sk_*</code></td>
</tr>
<tr>
<td><strong>Papel real</strong></td>
<td>Ingestão auditável, limpeza textual e extração de 28 <em>skills</em></td>
<td>Alimentar os gráficos SVG, o painel e os CSVs de BI/SQL</td>
</tr>
</tbody>
</table>
</div>
<div class="col-span-4 ssa-card ssa-card-navy flex flex-col justify-center">
<h3>Por que usamos os dois?</h3>
<p class="mt-1">O <strong>Data Lake</strong> permitiu coletar e minerar os textos dos boletins do SIMM e SineBahia; o <strong>Data Warehouse</strong> entregou o <em>Star Schema</em> padronizado que alimenta cada gráfico desta tela.</p>
</div>
</div>
</div>

<div class="ssa-footer">
<span>Fonte: IBGE API SIDRA v3 · MTE / Novo CAGED · RAIS · SIMM Salvador · Boletins SineBahia.</span>
<span><SlideCurrentNo /> / <SlidesTotal /></span>
</div>

<!--
Notas do apresentador (Slide 7):
- Destaque que esta arquitetura não ficou só no papel: nós efetivamente executamos as 3 camadas para construir esta apresentação.
- Na Bronze/Silver (Data Lake), baixamos os JSONs brutos da API do IBGE e os textos HTML dos boletins do SIMM e SineBahia (804 vagas brutas -> 270 perfis únicos e 28 skills).
- Na Gold (Data Warehouse), modelamos e geramos os 11 CSVs em Star Schema (4 fatos + 7 dimensões) e os datasets tipados que alimentam os gráficos ao vivo.
-->

---

# Como Tratamos os Dados: Pipeline ETL/ELT Executado no Projeto

<div class="ssa-lead">Cada número e vaga exibidos nesta apresentação passou por 5 etapas automatizadas de coleta, validação, limpeza e modelagem.</div>

<div class="ssa-body">
<SvgEtlPipeline />
<div class="grid grid-cols-3 gap-2.5">
<div class="ssa-card ssa-card-amber">
<h3>Caso Real 1: Lacuna IBGE (Pandemia)</h3>
<p class="mt-0.5">Entre <strong>2T/2020 e 1T/2022</strong>, o IBGE suspendeu o recorte municipal <code>N6</code> na coleta telefônica. <strong>O que fizemos:</strong> mantivemos <code>null</code> sem imputação artificial e usamos a Bahia como referência.</p>
</div>
<div class="ssa-card ssa-card-navy">
<h3>Caso Real 2: Escopo BA × Salvador</h3>
<p class="mt-0.5">Releases misturavam admissões da Bahia (1,04M) com o saldo de Salvador (+30,4k), e boletins misturavam interior/MG. <strong>O que fizemos:</strong> aplicamos checagem aritmética e filtro estrito para Salvador.</p>
</div>
<div class="ssa-card ssa-card-coral">
<h3>Caso Real 3: Censo 2022 e Nulos</h3>
<p class="mt-0.5">Extraímos a série já reponderada pelo <strong>Censo 2022 (NT 02/2025)</strong> em valores reais (IPCA) e convertemos salários <em>"A combinar"</em> em <code>null</code> para não distorcer a média das 270 vagas.</p>
</div>
</div>
</div>

<div class="ssa-footer">
<span>Fonte: IBGE API SIDRA v3 · MTE / Novo CAGED · RAIS · API SIMM Salvador · Boletins SineBahia.</span>
<span><SlideCurrentNo /> / <SlidesTotal /></span>
</div>

<!--
Notas do apresentador (Slide 8):
- Fale com propriedade sobre o que NÓS fizemos de verdade no tratamento:
  1. Na pandemia (2T/2020 a 1T/2022), descobrimos a lacuna oficial do IBGE para Salvador e optamos por preservar nulo em vez de inventar dado.
  2. No CAGED e no SineBahia, nossos scripts barraram mistura de números estaduais e vagas de outras cidades (Camaçari, Feira, Congonhas-MG).
  3. Nas 270 vagas, tratamos "A combinar" como nulo numérico para que a média real (R$ 2.009) refletisse apenas salários efetivamente informados.
-->

---

# Como Remediar: 3 Alavancas Preditivas para Reter Jovens na CLT

<div class="ssa-lead">Com a base higienizada, o Observatório sai do retrovisor descritivo e antecipa onde qualificar e intermediar em Salvador.</div>

<div class="ssa-body">
<div class="grid grid-cols-3 gap-3 flex-1">
<div class="ssa-card ssa-card-teal flex flex-col justify-between">
<div>
<span class="ssa-pill ssa-pill-teal mb-1.5">Alavanca 1 · Sazonalidade</span>
<h3>Antecipar Picos de Verão &amp; Carnaval</h3>
<p class="mt-1.5"><strong>Modelo:</strong> <code>Prophet / SARIMAX</code> com calendário móvel do Carnaval, fluxo aéreo e séries CAGED de Serviços e Comércio.</p>
<p class="mt-1.5"><strong>Remediação:</strong> abrir turmas rápidas do <em>Treinar para Empregar</em> <strong>60–90 dias antes</strong> da alta estação (hotelaria, gastronomia, eventos, vendas) para que o jovem chegue pronto à contratação.</p>
</div>
<div class="pt-2 mt-2 border-t border-slate-100 text-[0.7rem] font-semibold text-teal-800">Meta: converter vagas temporárias em retenção CLT</div>
</div>

<div class="ssa-card ssa-card-amber flex flex-col justify-between">
<div>
<span class="ssa-pill ssa-pill-amber mb-1.5">Alavanca 2 · Skill-Gap NLP</span>
<h3>Alinhar Cursos às Vagas Reais</h3>
<p class="mt-1.5"><strong>Modelo:</strong> <code>BERTimbau + Embeddings</code> comparando textos de vagas abertas (SIMM/portais) com a escolaridade dos candidatos.</p>
<p class="mt-1.5"><strong>Remediação:</strong> atualizar trimestralmente as trilhas <strong>SENAI/SENAC</strong> com microcredenciais digitais (Excel, atendimento digital, logística, NR) e programas de <strong>Jovem Aprendiz</strong> sem exigir CTPS prévia.</p>
</div>
<div class="pt-2 mt-2 border-t border-slate-100 text-[0.7rem] font-semibold text-amber-800">Meta: eliminar o descompasso Ensino Médio → Vaga</div>
</div>

<div class="ssa-card ssa-card-coral flex flex-col justify-between">
<div>
<span class="ssa-pill ssa-pill-coral mb-1.5">Alavanca 3 · Busca Ativa</span>
<h3>Priorizar Jovens 18–24 por Território</h3>
<p class="mt-1.5"><strong>Modelo:</strong> <code>LightGBM + SHAP</code> estimando risco de informalidade e desocupação prolongada por <strong>Prefeitura-Bairro</strong>.</p>
<p class="mt-1.5"><strong>Remediação:</strong> direcionar <strong>busca ativa afirmativa</strong> via CRAS/SIMM, auxílio-transporte e mentoria de primeiro emprego — <strong>jamais</strong> para barrar ou classificar negativamente candidatos.</p>
</div>
<div class="pt-2 mt-2 border-t border-slate-100 text-[0.7rem] font-semibold text-red-800">Meta: reduzir desocupação juvenil de 23,3% para &lt;15%</div>
</div>
</div>

<div class="ssa-card ssa-card-navy !py-2 flex items-center justify-between">
<span class="text-[0.74rem] text-slate-700"><strong>Camada Descritiva Integrada:</strong> acompanha mensalmente saldo CLT por CNAE, taxa de conversão do SIMM (encaminhados → colocados), rotatividade e renda real deflacionada.</span>
</div>
</div>

<div class="ssa-footer">
<span>Fonte: IBGE API SIDRA v3 · MTE / Novo CAGED · SEMDEC / SIMM Salvador · SENAI / SENAC.</span>
<span><SlideCurrentNo /> / <SlidesTotal /></span>
</div>

<!--
Notas do apresentador (Slide 8):
- Respondemos à terceira provocação: O QUE PODEMOS FAZER PARA REMEDIAR?
- Unimos políticas que Salvador JÁ tem (SIMM, Treinar para Empregar, parceria SENAI/SENAC, CRAS) com inteligência preditiva:
  1. Qualificar 60–90 dias ANTES do Verão/Carnaval;
  2. Usar NLP nas descrições de vagas para ensinar exatamente o que as empresas pedem;
  3. Usar classificação territorial (Prefeitura-Bairro) para busca ativa afirmativa de jovens de 18–24 anos com auxílio-transporte.
-->

---

# Protótipo Interativo: Painel de Decisão SEMDEC / SIMM

<div class="ssa-lead">Clique nos botões de faixa etária para simular a navegação executiva — dados reais do IBGE (2025–2026*) e CAGED (2025).</div>

<div class="ssa-body justify-center">
<SalvadorDashboard />
</div>

<div class="ssa-footer">
<span>Fonte: IBGE API SIDRA v3 (2025–3T/2026) · MTE / Novo CAGED 2025 · SEMDEC / SIMM Salvador.</span>
<span><SlideCurrentNo /> / <SlidesTotal /></span>
</div>

<!--
Notas do apresentador (Slide 9):
- INTERAÇÃO AO VIVO! Clique nos filtros ("18–24 anos", "25–39 anos", "40–59 anos", "60+ anos", "Todos") para demonstrar como um diretor ou secretário municipal navega do dado macro ao recorte acionável em segundos.
- Note como a recomendação prescritiva e o nível de alerta se adaptam automaticamente a cada faixa etária.
-->

---

# Data Storytelling: Como Comunicar a Diretores Não Técnicos

<div class="ssa-lead">Sem jargão estatístico: uma narrativa em 3 atos que traduz métricas complexas em decisão orçamentária imediata.</div>

<div class="ssa-body">
<div class="grid grid-cols-3 gap-3 flex-1">
<div v-click class="ssa-card ssa-card-teal flex flex-col justify-between">
<div>
<span class="ssa-pill ssa-pill-teal mb-2">Ato 1 · A Conquista</span>
<h2 class="!text-[0.95rem] !mb-2">"Salvador voltou a ser motor de empregos no Nordeste"</h2>
<p>Em quatro anos, derrubamos o desemprego pela metade — de <strong>17,9%</strong> para a mínima histórica de <strong>8,1%</strong> — e acumulamos <strong>+169 mil vagas CLT</strong> desde 2021, superando 707 mil empregos formais ativos.</p>
</div>
<div class="bg-teal-50 rounded-lg px-2.5 py-2 mt-2 text-[0.71rem] text-teal-900"><strong>Efeito na diretoria:</strong> valida o que já funciona e gera abertura para o próximo passo.</div>
</div>

<div v-click class="ssa-card ssa-card-coral flex flex-col justify-between">
<div>
<span class="ssa-pill ssa-pill-coral mb-2">Ato 2 · A Provocação</span>
<h2 class="!text-[0.95rem] !mb-2">"Mas a prosperidade ainda não alcança nossos jovens"</h2>
<p>Quase <strong>4 em cada 10</strong> trabalhadores (<strong>501 mil</strong>) seguem informais, e <strong>1 em cada 4 jovens</strong> de 18–24 anos continua sem trabalho (<strong>23,3%</strong>), ganhando menos da metade dos adultos (R$ 1.762 vs. R$ 4.014).</p>
</div>
<div class="bg-red-50 rounded-lg px-2.5 py-2 mt-2 text-[0.71rem] text-red-900"><strong>Efeito na diretoria:</strong> cria urgência clara — o gargalo é acesso e qualificação, não falta de vaga.</div>
</div>

<div v-click class="ssa-card ssa-card-amber flex flex-col justify-between">
<div>
<span class="ssa-pill ssa-pill-amber mb-2">Ato 3 · A Decisão</span>
<h2 class="!text-[0.95rem] !mb-2">"Qualificar antes da alta estação e focar nos 18–24"</h2>
<p>Direcionar o orçamento do <em>Treinar para Empregar</em> com 60 dias de antecedência para <strong>Serviços e Construção</strong> (90% das vagas), guiado pelas <em>skills</em> reais das vagas e medido por colocação formal no SIMM.</p>
</div>
<div class="bg-amber-50 rounded-lg px-2.5 py-2 mt-2 text-[0.71rem] text-amber-900"><strong>Efeito na diretoria:</strong> transforma verba social em retorno fiscal, renda real e produtividade.</div>
</div>
</div>
</div>

<div class="ssa-footer">
<span>Fonte: IBGE API SIDRA v3 · MTE / Novo CAGED · RAIS · SEMDEC / SIMM Salvador.</span>
<span><SlideCurrentNo /> / <SlidesTotal /></span>
</div>

<!--
Notas do apresentador (Slide 10):
- Este slide traduz todo o trabalho técnico para a mesa de decisão de diretores não técnicos.
- Repare que não citamos "Prophet", "BERTimbau" ou "Schema-on-Read" na fala executiva: focamos em conquista comprovada, tensão humana/econômica e alocação inteligente de recursos públicos.
-->

---

# Conformidade Legal (LGPD) e Ética Aplicadas no Projeto

<div class="ssa-lead">As salvaguardas jurídicas e éticas que efetivamente adotamos ao coletar, tratar e apresentar os dados de Salvador.</div>

<div class="ssa-body">
<div class="grid grid-cols-12 gap-3 flex-1 items-stretch">
<div class="col-span-7">
<LgpdMatrix />
</div>

<div class="col-span-5 flex flex-col justify-between gap-2">
<div class="ssa-card ssa-card-coral flex-1">
<h3>Risco 1: Viés Etário, Racial e de Gênero</h3>
<p class="mt-0.5"><strong>O que fizemos:</strong> abrimos a média municipal (8,1%) por idade, gênero e escolaridade, sinalizamos o CV amostral alto nos 14–17 anos e desenhamos recomendações 100% afirmativas.</p>
</div>
<div class="ssa-card ssa-card-amber flex-1">
<h3>Risco 2: Reidentificação de Cidadãos</h3>
<p class="mt-0.5"><strong>O que fizemos:</strong> não ingerimos microdados nominais, CPF ou CEP; usamos apenas séries agregadas oficiais (IBGE/CAGED/SIMM) e modelamos território em 10 Prefeituras-Bairro.</p>
</div>
<div class="ssa-card ssa-card-navy flex-1">
<h3>Risco 3: Exclusão Digital na Amostra</h3>
<p class="mt-0.5"><strong>O que fizemos:</strong> não dependemos só de vagas online — triangulamos os 270 perfis do SIMM/SineBahia com a PNAD Contínua (IBGE) para dar visibilidade aos 501 mil informais.</p>
</div>
</div>
</div>
</div>

<div class="ssa-footer">
<span>Fonte: LGPD (Lei nº 13.709/2018) · LAI (Lei nº 12.527/2011) · IBGE · MTE · SIMM Salvador.</span>
<span><SlideCurrentNo /> / <SlidesTotal /></span>
</div>

<!--
Notas do apresentador (Slide 12):
- Destaque o que NÓS efetivamente aplicamos para gerar esta apresentação com rigor ético e conformidade LGPD:
  1. Zero PII (nenhum CPF, nome ou endereço) foi baixado ou salvo no projeto.
  2. Dados sensíveis como gênero e raça/cor foram tratados somente em totais agregados oficiais para evidenciar desigualdades.
  3. Triangulamos as 270 vagas de portais/boletins com a PNAD Contínua para não apagar os 501 mil trabalhadores informais.
  4. Passe o mouse sobre qualquer artigo da tabela para mostrar o texto oficial da LGPD à banca!
-->

---
layout: end
---

<div class="h-full flex flex-col justify-between py-2">
<div class="text-xs font-bold uppercase tracking-widest text-teal-300">Conclusão · Observatório de Emprego e Renda de Salvador</div>
<div class="my-auto">
<h1 class="!text-[2.15rem] !leading-[1.15] !mb-4 text-white">Formalizar a juventude é transformar o recorde de vagas em futuro sustentável para Salvador.</h1>
<div class="grid grid-cols-3 gap-3 mt-4">
<div class="bg-white/10 border border-white/15 rounded-xl p-3.5">
<div class="text-red-300 text-xs font-bold uppercase">1. O Diagnóstico</div>
<p class="!text-xs !text-slate-200 mt-1">Desocupação na mínima de <strong>8,1%</strong>, mas <strong>23,3%</strong> nos 18–24 anos e <strong>501 mil informais</strong> exigem ação focalizada.</p>
</div>
<div class="bg-white/10 border border-white/15 rounded-xl p-3.5">
<div class="text-teal-300 text-xs font-bold uppercase">2. A Remediação</div>
<p class="!text-xs !text-slate-200 mt-1"><strong>Lakehouse + ETL + IA</strong> antecipam o ciclo Verão/Carnaval e conectam <em>skills</em> reais ao <em>Treinar para Empregar</em>.</p>
</div>
<div class="bg-white/10 border border-white/15 rounded-xl p-3.5">
<div class="text-amber-300 text-xs font-bold uppercase">3. A Confiança</div>
<p class="!text-xs !text-slate-200 mt-1"><strong>LGPD + Ética</strong> asseguram k-anonimato, auditoria de viés e decisões sempre <em>human-in-the-loop</em>.</p>
</div>
</div>
</div>
<div class="flex items-center justify-between pt-3 border-t border-white/15 text-[0.7rem] text-slate-300">
<span>Fontes: IBGE API SIDRA v3 (2022–3T/2026) · MTE Novo CAGED &amp; RAIS · SEI-BA · SEMDEC / SIMM Salvador</span>
<span class="font-mono text-teal-300"><SlideCurrentNo /> / <SlidesTotal /></span>
</div>
</div>

<!--
Notas do apresentador (Slide 12 — Encerramento):
- Retome a provocação inicial para fechar o arco narrativo: o recorde de empregos de Salvador só vira desenvolvimento sustentável se incluirmos os 41 mil jovens desocupados e os 501 mil informais.
- Agradeça e abra para perguntas da banca/diretoria!
-->
