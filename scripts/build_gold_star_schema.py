"""
Gera os CSVs completos da Camada Gold (Data Warehouse — Star Schema)
em data/gold_csv/ a partir dos datasets reais extraídos:
  - data/ibge_salvador.json
  - data/caged_salvador.json
  - data/vagas_salvador.json

Codificação UTF-8 com BOM (utf-8-sig) para abertura imediata no Excel em Português.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_DIR = DATA_DIR / "gold_csv"


def write_csv(filename: str, fieldnames: list[str], rows: list[dict]) -> int:
    path = OUT_DIR / filename
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    ibge = json.loads((DATA_DIR / "ibge_salvador.json").read_text(encoding="utf-8"))
    caged = json.loads((DATA_DIR / "caged_salvador.json").read_text(encoding="utf-8"))
    vagas = json.loads((DATA_DIR / "vagas_salvador.json").read_text(encoding="utf-8"))["vagas"]

    # ------------------------------------------------------------------
    # 1. dim_tempo.csv
    # ------------------------------------------------------------------
    dim_tempo = []
    tempo_map: dict[str, int] = {}
    sk = 1
    for y in range(2021, 2027):
        # Annual key
        k_y = str(y)
        tempo_map[k_y] = sk
        dim_tempo.append({
            "sk_tempo": sk,
            "periodo_cod": k_y,
            "ano": y,
            "trimestre": "",
            "periodicidade": "Anual",
            "flag_alta_estacao_salvador": 0,
        })
        sk += 1
        # Quarterly keys
        max_q = 3 if y == 2026 else 4
        for q in range(1, max_q + 1):
            k_q = f"{y}0{q}"
            tempo_map[k_q] = sk
            dim_tempo.append({
                "sk_tempo": sk,
                "periodo_cod": k_q,
                "ano": y,
                "trimestre": f"{q}T/{y}",
                "periodicidade": "Trimestral",
                "flag_alta_estacao_salvador": 1 if q in (1, 4) else 0,
            })
            sk += 1

    # ------------------------------------------------------------------
    # 2. dim_territorio.csv
    # ------------------------------------------------------------------
    dim_territorio = [
        {"sk_territorio": 1, "cod_ibge": "2927408", "nivel": "Município", "nome": "Salvador (BA)", "uf": "BA", "regiao": "Nordeste"},
        {"sk_territorio": 2, "cod_ibge": "29", "nivel": "UF", "nome": "Bahia", "uf": "BA", "regiao": "Nordeste"},
        {"sk_territorio": 3, "cod_ibge": "1", "nivel": "País", "nome": "Brasil", "uf": "BR", "regiao": "Brasil"},
    ]
    prefeituras_bairro = [
        "Centro / Brotas", "Subúrbio / Ilhas", "Cajazeiras", "Itapuã / Ipitanga",
        "Cidade Baixa", "Barra / Pituba", "Liberdade / São Caetano",
        "Cabula / Tancredo Neves", "Pau da Lima", "Valéria",
    ]
    for idx, pb in enumerate(prefeituras_bairro, start=4):
        dim_territorio.append({
            "sk_territorio": idx,
            "cod_ibge": "2927408",
            "nivel": "Prefeitura-Bairro",
            "nome": pb,
            "uf": "BA",
            "regiao": "Salvador",
        })
    geo_key_to_sk = {
        "N6_2927408_Salvador (BA)": 1,
        "N3_29_Bahia": 2,
        "N1_1_Brasil": 3,
    }

    # ------------------------------------------------------------------
    # 3. dim_faixa_etaria.csv
    # ------------------------------------------------------------------
    age_defs = [
        (1, "95253", "Total", "95253|Total", 0),
        (2, "114535", "14-17", "114535|14 a 17 anos", 0),
        (3, "100052", "18-24", "100052|18 a 24 anos", 1),
        (4, "108875", "25-39", "108875|25 a 39 anos", 0),
        (5, "99127", "40-59", "99127|40 a 59 anos", 0),
        (6, "3302", "60+", "3302|60 anos ou mais", 0),
    ]
    dim_faixa_etaria = [
        {
            "sk_faixa_etaria": sk_a,
            "cod_ibge_c58": cod,
            "faixa_padrao": lbl,
            "flag_juventude_18_24": flg,
        }
        for sk_a, cod, lbl, _, flg in age_defs
    ]

    # ------------------------------------------------------------------
    # 4. dim_setor_cnae.csv
    # ------------------------------------------------------------------
    rais = caged["rais_2023_estoque_salvador"]
    setor_defs = [
        (1, "Total", 0, 100.0),
        (2, "Serviços", 1, rais["servicos_pct"]),
        (3, "Comércio", 1, rais["comercio_pct"]),
        (4, "Construção Civil", 0, rais["construcao_pct"]),
        (5, "Indústria", 0, rais["industria_pct"]),
        (6, "Logística", 0, ""),
        (7, "Saúde", 0, ""),
        (8, "Agropecuária", 0, rais["agropecuaria_pct"]),
    ]
    dim_setor = [
        {
            "sk_setor": s_id,
            "grande_setor": nome,
            "flag_cadeia_turismo": tur,
            "participacao_rais_2023_pct": pct,
        }
        for s_id, nome, tur, pct in setor_defs
    ]
    setor_map = {
        "Total": 1,
        "Serviços": 2,
        "Comércio": 3,
        "Construção Civil": 4,
        "Indústria": 5,
        "Indústria Geral": 5,
        "Logística": 6,
        "Saúde": 7,
        "Agropecuária": 8,
        "Agropecuária / Res.": 8,
    }

    # ------------------------------------------------------------------
    # 5. dim_ocupacao_cbo.csv & 7. dim_competencia_skill.csv
    # ------------------------------------------------------------------
    ocup_map: dict[str, int] = {}
    dim_ocupacao = []
    skill_map: dict[str, int] = {}
    dim_skill = []

    def skill_category(s: str) -> str:
        sl = s.lower()
        if any(k in sl for k in ["nr-", "coren", "crp", "reg. mte", "curso", "cnh", "ear"]):
            return "Certificação / Habilitação"
        if any(k in sl for k in ["excel", "office", "informática", "totvs", "autocad"]):
            return "Digital / Software"
        if any(k in sl for k in ["escala", "fechamento", "viagens", "temporária", "pcd", "aprendiz"]):
            return "Regime / Disponibilidade"
        return "Competência Funcional"

    for v in vagas:
        cargo = v["cargo"]
        if cargo not in ocup_map:
            sk_o = len(dim_ocupacao) + 1
            ocup_map[cargo] = sk_o
            dim_ocupacao.append({
                "sk_ocupacao": sk_o,
                "titulo_ocupacao": cargo,
                "especialidade": v["especialidade"],
                "setor_predominante": v["setor"],
                "escolaridade_predominante": v["escolaridade"],
            })
        for raw_sk in [x.strip() for x in v["skills"].split("·") if x.strip()]:
            if raw_sk not in skill_map:
                sk_s = len(dim_skill) + 1
                skill_map[raw_sk] = sk_s
                dim_skill.append({
                    "sk_skill": sk_s,
                    "nome_skill": raw_sk,
                    "categoria": skill_category(raw_sk),
                })

    # ------------------------------------------------------------------
    # 6. dim_perfil_demografico.csv
    # ------------------------------------------------------------------
    dim_perfil = [
        {"sk_perfil": 1, "tipo_recorte": "Sexo", "categoria": "Total", "cod_ibge": "6794"},
        {"sk_perfil": 2, "tipo_recorte": "Sexo", "categoria": "Homens", "cod_ibge": "4"},
        {"sk_perfil": 3, "tipo_recorte": "Sexo", "categoria": "Mulheres", "cod_ibge": "5"},
        {"sk_perfil": 4, "tipo_recorte": "Instrução", "categoria": "Sem instrução", "cod_ibge": "120706"},
        {"sk_perfil": 5, "tipo_recorte": "Instrução", "categoria": "Fundamental incompleto", "cod_ibge": "11779"},
        {"sk_perfil": 6, "tipo_recorte": "Instrução", "categoria": "Fundamental completo", "cod_ibge": "11628"},
        {"sk_perfil": 7, "tipo_recorte": "Instrução", "categoria": "Médio incompleto", "cod_ibge": "11629"},
        {"sk_perfil": 8, "tipo_recorte": "Instrução", "categoria": "Médio completo", "cod_ibge": "11630"},
        {"sk_perfil": 9, "tipo_recorte": "Instrução", "categoria": "Superior incompleto", "cod_ibge": "11631"},
        {"sk_perfil": 10, "tipo_recorte": "Instrução", "categoria": "Superior completo", "cod_ibge": "11632"},
    ]

    # ------------------------------------------------------------------
    # 8. fato_pnad_trimestral.csv (real IBGE SIDRA 2021Q1-2026Q3)
    # ------------------------------------------------------------------
    t4099 = ibge["tabelas"]["t4099_desocupacao_subutilizacao"]
    t4094 = ibge["tabelas"]["t4094_idade_forca_informalidade"]
    t5437 = ibge["tabelas"]["t5437_rendimento_por_idade"]
    t6397 = ibge["tabelas"]["t6397_subutilizacao_idade_ba_br"]

    fato_pnad = []
    periods = sorted(t4099["4099"]["series"]["total|Total"]["N6_2927408_Salvador (BA)"].keys())
    for geo_key, sk_terr in geo_key_to_sk.items():
        for sk_age, _, _, raw_age_key, _ in age_defs:
            for p in periods:
                desoc = t4094["4099"]["series"][raw_age_key][geo_key].get(p)
                inf = t4094["12466"]["series"][raw_age_key][geo_key].get(p)
                renda = t5437["5933"]["series"][raw_age_key][geo_key].get(p)
                pop14 = t4094["1641"]["series"][raw_age_key][geo_key].get(p)
                ft = t4094["4088"]["series"][raw_age_key][geo_key].get(p)
                ocup = t4094["4090"]["series"][raw_age_key][geo_key].get(p)
                des_n = t4094["4092"]["series"][raw_age_key][geo_key].get(p)
                inf_n = t4094["4723"]["series"][raw_age_key][geo_key].get(p)
                if sk_age == 1:
                    subut = t4099["4118"]["series"]["total|Total"][geo_key].get(p)
                else:
                    subut = t6397["4118"]["series"][raw_age_key].get(geo_key, {}).get(p)
                fato_pnad.append({
                    "sk_tempo": tempo_map[p],
                    "sk_territorio": sk_terr,
                    "sk_faixa_etaria": sk_age,
                    "pop_14_mais_mil": "" if pop14 is None else pop14,
                    "forca_trabalho_mil": "" if ft is None else ft,
                    "ocupados_mil": "" if ocup is None else ocup,
                    "desocupados_mil": "" if des_n is None else des_n,
                    "informais_mil": "" if inf_n is None else inf_n,
                    "taxa_desocupacao_pct": "" if desoc is None else desoc,
                    "taxa_subutilizacao_pct": "" if subut is None else subut,
                    "taxa_informalidade_pct": "" if inf is None else inf,
                    "rendimento_medio_real_brl": "" if renda is None else renda,
                })

    # ------------------------------------------------------------------
    # 9. fato_emprego_caged.csv
    # ------------------------------------------------------------------
    fato_caged = []
    for row in caged["saldo_anual_salvador"]:
        ano_clean = row["ano"].replace("*", "")
        sk_t = tempo_map[ano_clean]
        # Salvador total
        fato_caged.append({
            "sk_tempo": sk_t,
            "sk_territorio": 1,
            "sk_setor": 1,
            "saldo_clt": row["saldo"],
            "participacao_pct": row["part_ba_pct"],
            "nota": row["nota"],
        })
        # Bahia total benchmark
        fato_caged.append({
            "sk_tempo": sk_t,
            "sk_territorio": 2,
            "sk_setor": 1,
            "saldo_clt": row["bahia"],
            "participacao_pct": 100.0,
            "nota": "Benchmark estadual Bahia (MTE / SEI-BA)",
        })
    # Salvador sectoral 2025
    for sec in caged["saldo_por_setor_2025"]:
        fato_caged.append({
            "sk_tempo": tempo_map["2025"],
            "sk_territorio": 1,
            "sk_setor": setor_map[sec["setor"]],
            "saldo_clt": sec["saldo"],
            "participacao_pct": sec["participacao_pct"],
            "nota": "Abertura setorial Salvador 2025 (Novo CAGED)",
        })

    # ------------------------------------------------------------------
    # 10. fato_intermediacao_simm.csv
    # ------------------------------------------------------------------
    fato_simm = []
    for row in caged["simm_salvador_colocacoes"]:
        ano_clean = row["ano"].replace("*", "")
        negras_abs = round(row["total"] * (row["negras_pct"] / 100.0))
        fato_simm.append({
            "sk_tempo": tempo_map[ano_clean],
            "sk_territorio": 1,
            "colocacoes_total": row["total"],
            "colocacoes_pessoas_negras": negras_abs,
            "pct_pessoas_negras": row["negras_pct"],
        })

    # ------------------------------------------------------------------
    # 11. fato_vagas_skills_nlp.csv
    # ------------------------------------------------------------------
    fato_vagas = []
    for v in vagas:
        skills_list = [x.strip() for x in v["skills"].split("·") if x.strip()] or ["Disponibilidade / rotina do cargo"]
        for s_name in skills_list:
            fato_vagas.append({
                "id_vaga": v["id"],
                "sk_ocupacao": ocup_map[v["cargo"]],
                "sk_setor": setor_map[v["setor"]],
                "sk_skill": skill_map[s_name],
                "sk_territorio": 1,
                "fonte_vaga": v["fonte"],
                "escolaridade": v["escolaridade"],
                "experiencia": v["experiencia"],
                "aceita_sem_exp": 1 if v["aceitaSemExp"] else 0,
                "qtd_vagas": v["qtdVagas"],
                "salario_brl": "" if v["salario"] is None else v["salario"],
                "faixa_salarial": v["faixaSalarial"],
                "data_boletim": v["dataBoletim"],
            })

    # Write all 11 CSVs
    outputs = [
        ("dim_tempo.csv", ["sk_tempo", "periodo_cod", "ano", "trimestre", "periodicidade", "flag_alta_estacao_salvador"], dim_tempo),
        ("dim_territorio.csv", ["sk_territorio", "cod_ibge", "nivel", "nome", "uf", "regiao"], dim_territorio),
        ("dim_faixa_etaria.csv", ["sk_faixa_etaria", "cod_ibge_c58", "faixa_padrao", "flag_juventude_18_24"], dim_faixa_etaria),
        ("dim_setor_cnae.csv", ["sk_setor", "grande_setor", "flag_cadeia_turismo", "participacao_rais_2023_pct"], dim_setor),
        ("dim_ocupacao_cbo.csv", ["sk_ocupacao", "titulo_ocupacao", "especialidade", "setor_predominante", "escolaridade_predominante"], dim_ocupacao),
        ("dim_perfil_demografico.csv", ["sk_perfil", "tipo_recorte", "categoria", "cod_ibge"], dim_perfil),
        ("dim_competencia_skill.csv", ["sk_skill", "nome_skill", "categoria"], dim_skill),
        ("fato_pnad_trimestral.csv", ["sk_tempo", "sk_territorio", "sk_faixa_etaria", "pop_14_mais_mil", "forca_trabalho_mil", "ocupados_mil", "desocupados_mil", "informais_mil", "taxa_desocupacao_pct", "taxa_subutilizacao_pct", "taxa_informalidade_pct", "rendimento_medio_real_brl"], fato_pnad),
        ("fato_emprego_caged.csv", ["sk_tempo", "sk_territorio", "sk_setor", "saldo_clt", "participacao_pct", "nota"], fato_caged),
        ("fato_intermediacao_simm.csv", ["sk_tempo", "sk_territorio", "colocacoes_total", "colocacoes_pessoas_negras", "pct_pessoas_negras"], fato_simm),
        ("fato_vagas_skills_nlp.csv", ["id_vaga", "sk_ocupacao", "sk_setor", "sk_skill", "sk_territorio", "fonte_vaga", "escolaridade", "experiencia", "aceita_sem_exp", "qtd_vagas", "salario_brl", "faixa_salarial", "data_boletim"], fato_vagas),
    ]

    print(f"=== CAMADA GOLD CSVs GERADOS EM {OUT_DIR} ===")
    for fname, cols, rows in outputs:
        n = write_csv(fname, cols, rows)
        print(f"  {fname:30s} -> {n:4d} linhas | {len(cols)} colunas")


if __name__ == "__main__":
    main()
