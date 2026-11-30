# Observatório de Emprego e Renda — Salvador (BA)

Projeto de Engenharia e Análise de Dados sobre **Emprego e Renda na Cidade de Salvador (`IBGE 2927408`)** — horizonte de **5+ anos (2021–2026)** com granularidade etária e setorial, focado na provocação central do afastamento juvenil do emprego formal, estruturado em **[Slidev](https://sli.dev/)** com gráficos vetoriais SVG de alta resolução.

## Narrativa da Apresentação (10 Slides)

1. **Capa (Provocação):** Recorde de empregos (8,1%) × crise juvenil (23,3% nos 18–24) e 501 mil informais.
2. **Paradoxo de Salvador (2022–3T/2026):** Evolução trimestral interativa (SVG) de desocupação, subutilização e informalidade + Novo CAGED (+169,1 mil vagas).
3. **Abismo Etário (18–24 anos):** Desocupação, informalidade (curva em "U") e renda real por faixa etária.
4. **O que afasta os jovens do emprego formal:** Salário de entrada, barreira de experiência/*skill-gap*, concentração em Serviços (76,4%) e desigualdade de base.
5. **Explorador Dinâmico — 270 Perfis Reais (SineBahia & SIMM Salvador · 1.636 postos):** Filtrável por fonte, setor, escolaridade, experiência e busca livre, com alternância ao vivo entre **Tabela**, **Gráfico de Barras** e **Gráfico de Pizza (Donut)**.
6. **E se NÃO remediarmos?** Projeção ilustrativa 2027–2030 e os 4 custos da inação (efeito cicatriz, bomba previdenciária, apagão em Serviços e fuga de talentos).
7. **Plano de Remediação (3 Alavancas Preditivas):** Sazonalidade Verão/Carnaval (`Prophet`), *Skill-Gap* (`BERTimbau`) e busca ativa territorial (`LightGBM + SHAP`).
8. **Protótipo Interativo:** Painel executivo SEMDEC/SIMM com filtro clicável por faixa etária.
9. **Conformidade LGPD & Ética:** Matriz da Lei nº 13.709/2018 e contramedidas contra viés algorítmico, reidentificação e exclusão digital.
10. **Encerramento:** Síntese executiva e fontes oficiais.

## Como Executar

```powershell
# Iniciar apresentação interativa (Modo Apresentador em /presenter)
npm run dev

# Build estático de produção
npm run build

# Re-extrair dados ao vivo da API oficial do IBGE SIDRA
npm run fetch:ibge
python scripts/build_presentation_data.py
```
