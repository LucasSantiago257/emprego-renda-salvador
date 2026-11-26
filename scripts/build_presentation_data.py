"""
Compila data/ibge_salvador.json + data/caged_salvador.json em
data/presentation_data.ts para consumo tipado pelos componentes Vue no Slidev.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IBGE_PATH = ROOT / "data" / "ibge_salvador.json"
CAGED_PATH = ROOT / "data" / "caged_salvador.json"
OUT_TS = ROOT / "data" / "presentation_data.ts"


def annual_avg(series: dict[str, float | None], year: str) -> float | None:
    vals = [v for k, v in series.items() if k.startswith(year) and v is not None]
    return round(sum(vals) / len(vals), 1) if vals else None


def fmt_quarter(p: str) -> str:
    return f"{p[4:]}T/{p[2:4]}"


def main() -> None:
    ibge = json.loads(IBGE_PATH.read_text(encoding="utf-8"))
    caged = json.loads(CAGED_PATH.read_text(encoding="utf-8"))

    t4099 = ibge["tabelas"]["t4099_desocupacao_subutilizacao"]
    t4094 = ibge["tabelas"]["t4094_idade_forca_informalidade"]
    t5437 = ibge["tabelas"]["t5437_rendimento_por_idade"]
    t5436 = ibge["tabelas"]["t5436_rendimento_por_sexo"]
    t4095 = ibge["tabelas"]["t4095_instrucao_desocup_informal"]
    t5438 = ibge["tabelas"]["t5438_rendimento_por_instrucao"]

    SSA = "N6_2927408_Salvador (BA)"
    BA = "N3_29_Bahia"
    BR = "N1_1_Brasil"

    # Trimestres com dados oficiais publicados para Salvador (2022Q2 a 2026Q3 = 18 trimestres)
    all_periods = sorted(t4099["4099"]["series"]["total|Total"][SSA].keys())
    ssa_periods = [p for p in all_periods if p >= "202202"]

    quarterly = {
        "labels": [fmt_quarter(p) for p in ssa_periods],
        "desocupacao_ssa": [t4099["4099"]["series"]["total|Total"][SSA][p] for p in ssa_periods],
        "desocupacao_ba": [t4099["4099"]["series"]["total|Total"][BA][p] for p in ssa_periods],
        "desocupacao_br": [t4099["4099"]["series"]["total|Total"][BR][p] for p in ssa_periods],
        "subutilizacao_ssa": [t4099["4118"]["series"]["total|Total"][SSA][p] for p in ssa_periods],
        "subutilizacao_ba": [t4099["4118"]["series"]["total|Total"][BA][p] for p in ssa_periods],
        "subutilizacao_br": [t4099["4118"]["series"]["total|Total"][BR][p] for p in ssa_periods],
        "informalidade_ssa": [t4094["12466"]["series"]["95253|Total"][SSA][p] for p in ssa_periods],
        "informalidade_ba": [t4094["12466"]["series"]["95253|Total"][BA][p] for p in ssa_periods],
        "informalidade_br": [t4094["12466"]["series"]["95253|Total"][BR][p] for p in ssa_periods],
        "renda_real_ssa": [t5437["5933"]["series"]["95253|Total"][SSA][p] for p in ssa_periods],
        "renda_real_ba": [t5437["5933"]["series"]["95253|Total"][BA][p] for p in ssa_periods],
        "renda_real_br": [t5437["5933"]["series"]["95253|Total"][BR][p] for p in ssa_periods],
    }

    age_order = [
        ("114535|14 a 17 anos", "14–17 anos"),
        ("100052|18 a 24 anos", "18–24 anos"),
        ("108875|25 a 39 anos", "25–39 anos"),
        ("99127|40 a 59 anos", "40–59 anos"),
        ("3302|60 anos ou mais", "60+ anos"),
    ]

    age_groups = []
    for raw_key, short_label in age_order:
        d_s = t4094["4099"]["series"][raw_key][SSA]
        i_s = t4094["12466"]["series"][raw_key][SSA]
        r_s = t5437["5933"]["series"][raw_key][SSA]
        o_s = t4094["4090"]["series"][raw_key][SSA]
        u_s = t4094["4092"]["series"][raw_key][SSA]
        inf_n = t4094["4723"]["series"][raw_key][SSA]
        age_groups.append(
            {
                "key": short_label,
                "desoc_2022": annual_avg(d_s, "2022"),
                "desoc_2025": annual_avg(d_s, "2025"),
                "desoc_2026": annual_avg(d_s, "2026"),
                "informal_2022": annual_avg(i_s, "2022"),
                "informal_2025": annual_avg(i_s, "2025"),
                "informal_2026": annual_avg(i_s, "2026"),
                "renda_2022": round(annual_avg(r_s, "2022") or 0),
                "renda_2025": round(annual_avg(r_s, "2025") or 0),
                "renda_2026": round(annual_avg(r_s, "2026") or 0),
                "ocupados_mil_2025": annual_avg(o_s, "2025"),
                "desocupados_mil_2025": annual_avg(u_s, "2025"),
                "informais_mil_2025": annual_avg(inf_n, "2025"),
            }
        )

    educ_order = [
        ("120706|Sem instrução e menos de 1 ano de estudo", "Sem instrução"),
        ("11779|Ensino fundamental incompleto ou equivalente", "Fund. incomp."),
        ("11628|Ensino fundamental completo ou equivalente", "Fund. comp."),
        ("11629|Ensino médio incompleto ou equivalente", "Médio incomp."),
        ("11630|Ensino médio completo ou equivalente", "Médio comp."),
        ("11631|Ensino superior incompleto ou equivalente", "Sup. incomp."),
        ("11632|Ensino superior completo ou equivalente", "Sup. comp."),
    ]
    education_2025 = []
    for raw_key, short_label in educ_order:
        education_2025.append(
            {
                "nivel": short_label,
                "desoc_2025": annual_avg(t4095["4099"]["series"][raw_key][SSA], "2025"),
                "informal_2025": annual_avg(t4095["12466"]["series"][raw_key][SSA], "2025"),
                "renda_2025": round(annual_avg(t5438["5933"]["series"][raw_key][SSA], "2025") or 0),
            }
        )

    gender_income = {
        "years": ["2022*", "2023", "2024", "2025", "2026*"],
        "homens": [
            round(annual_avg(t5436["5933"]["series"]["4|Homens"][SSA], y) or 0)
            for y in ["2022", "2023", "2024", "2025", "2026"]
        ],
        "mulheres": [
            round(annual_avg(t5436["5933"]["series"]["5|Mulheres"][SSA], y) or 0)
            for y in ["2022", "2023", "2024", "2025", "2026"]
        ],
    }

    summary = {
        "latest_quarter": "3T/2026",
        "desoc_3t2026": t4099["4099"]["series"]["total|Total"][SSA]["202603"],
        "desoc_pico_3t2022": t4099["4099"]["series"]["total|Total"][SSA]["202203"],
        "subut_3t2026": t4099["4118"]["series"]["total|Total"][SSA]["202603"],
        "subut_2t2022": t4099["4118"]["series"]["total|Total"][SSA]["202202"],
        "informal_3t2026": t4094["12466"]["series"]["95253|Total"][SSA]["202603"],
        "informais_mil_3t2026": t4094["4723"]["series"]["95253|Total"][SSA]["202603"],
        "ocupados_mil_3t2026": t4094["4090"]["series"]["95253|Total"][SSA]["202603"],
        "desocupados_mil_3t2026": t4094["4092"]["series"]["95253|Total"][SSA]["202603"],
        "renda_3t2026": t5437["5933"]["series"]["95253|Total"][SSA]["202603"],
        "renda_media_2026": round(annual_avg(t5437["5933"]["series"]["95253|Total"][SSA], "2026") or 0),
    }

    compiled = {
        "summary": summary,
        "quarterly": quarterly,
        "ageGroups": age_groups,
        "education2025": education_2025,
        "genderIncome": gender_income,
        "cagedAnnual": caged["saldo_anual_salvador"],
        "cagedSectors2025": caged["saldo_por_setor_2025"],
        "cagedTotal5y": caged["acumulado_2021_2025"],
        "cagedTotal2026": caged["acumulado_2021_set2026"],
        "rais2023": caged["rais_2023_estoque_salvador"],
        "simmAnnual": caged["simm_salvador_colocacoes"],
        "simmTotal": caged["simm_acumulado_2022_out2026"],
        "cagedBenchmarks": caged["benchmarks_salariais_e_idade"],
    }

    ts_content = (
        "// Auto-generated from data/ibge_salvador.json & data/caged_salvador.json\n"
        "// Run: python scripts/build_presentation_data.py\n\n"
        f"export const presentationData = {json.dumps(compiled, ensure_ascii=False, indent=2)} as const\n"
    )
    OUT_TS.write_text(ts_content, encoding="utf-8")
    print(f"Generated {OUT_TS} ({OUT_TS.stat().st_size:,} bytes)")
    print("Latest 3T/2026 summary:", summary)


if __name__ == "__main__":
    main()
