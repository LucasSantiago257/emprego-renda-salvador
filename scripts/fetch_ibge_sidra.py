"""
Extração oficial de dados da PNAD Contínua Trimestral (IBGE / API SIDRA v3)
Município: Salvador-BA (código IBGE 2927408), com benchmarks Bahia (29) e Brasil (1).
Período: 2021Q1 a 2026Q3 (últimos 5+ anos, série reponderada pelo Censo 2022).
"""
import json
import os
import urllib.request
from pathlib import Path
from typing import Any

PERIODS = "|".join(
    f"{y}0{q}"
    for y in range(2021, 2027)
    for q in range(1, 5)
    if not (y == 2026 and q > 3)
)

LOCALIDADES = "N1[1]|N3[29]|N6[2927408]"
LOCALIDADES_UF_BR = "N1[1]|N3[29]"

OUT_DIR = Path(__file__).resolve().parent.parent / "data"
OUT_FILE = OUT_DIR / "ibge_salvador.json"


def fetch_json(url: str) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": "A3-Data-Salvador/1.0"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read().decode("utf-8"))


def parse_val(v: str) -> float | None:
    if v in (None, "", "...", "-", "..", "X"):
        return None
    try:
        return float(v)
    except ValueError:
        return None


def simplify_agregado(raw: list[dict]) -> dict:
    """
    Converte resposta da API IBGE v3/agregados em dicionário indexado por:
    var_id -> class_cat_label -> geo_name -> {period: value}
    """
    out: dict[str, Any] = {}
    for var_block in raw:
        var_id = str(var_block["id"])
        var_name = var_block["variavel"]
        unidade = var_block["unidade"]
        out[var_id] = {"nome": var_name, "unidade": unidade, "series": {}}
        for res in var_block.get("resultados", []):
            classifs = res.get("classificacoes", [])
            if classifs:
                cat_dict = classifs[0].get("categoria", {})
                cat_id, cat_label = next(iter(cat_dict.items()))
                cat_key = f"{cat_id}|{cat_label}"
            else:
                cat_key = "total|Total"
            out[var_id]["series"].setdefault(cat_key, {})
            for serie_obj in res.get("series", []):
                loc = serie_obj["localidade"]
                geo_key = f"{loc['nivel']['id']}_{loc['id']}_{loc['nome']}"
                serie_clean = {
                    p: parse_val(val) for p, val in serie_obj.get("serie", {}).items()
                }
                out[var_id]["series"][cat_key][geo_key] = serie_clean
    return out


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    queries = {
        "t4099_desocupacao_subutilizacao": (
            f"https://servicodados.ibge.gov.br/api/v3/agregados/4099/periodos/{PERIODS}"
            f"/variaveis/4099|4114|4116|4118?localidades={LOCALIDADES}"
        ),
        "t4094_idade_forca_informalidade": (
            f"https://servicodados.ibge.gov.br/api/v3/agregados/4094/periodos/{PERIODS}"
            f"/variaveis/1641|4088|4090|4092|4094|4096|4099|12466|4723"
            f"?localidades={LOCALIDADES}&classificacao=58[all]"
        ),
        "t5437_rendimento_por_idade": (
            f"https://servicodados.ibge.gov.br/api/v3/agregados/5437/periodos/{PERIODS}"
            f"/variaveis/5932|5933?localidades={LOCALIDADES}&classificacao=58[all]"
        ),
        "t5436_rendimento_por_sexo": (
            f"https://servicodados.ibge.gov.br/api/v3/agregados/5436/periodos/{PERIODS}"
            f"/variaveis/5933?localidades={LOCALIDADES}&classificacao=2[all]"
        ),
        "t4095_instrucao_desocup_informal": (
            f"https://servicodados.ibge.gov.br/api/v3/agregados/4095/periodos/{PERIODS}"
            f"/variaveis/4099|12466?localidades=N6[2927408]&classificacao=1568[all]"
        ),
        "t5438_rendimento_por_instrucao": (
            f"https://servicodados.ibge.gov.br/api/v3/agregados/5438/periodos/{PERIODS}"
            f"/variaveis/5933?localidades=N6[2927408]&classificacao=1568[all]"
        ),
        "t6397_subutilizacao_idade_ba_br": (
            f"https://servicodados.ibge.gov.br/api/v3/agregados/6397/periodos/{PERIODS}"
            f"/variaveis/4099|4118?localidades={LOCALIDADES_UF_BR}&classificacao=58[all]"
        ),
    }

    payload: dict[str, Any] = {
        "metadata": {
            "fonte": "IBGE - Pesquisa Nacional por Amostra de Domicílios Contínua (PNAD Contínua Trimestral)",
            "api": "https://servicodados.ibge.gov.br/api/v3/agregados",
            "municipio": "Salvador - BA (IBGE 2927408)",
            "benchmarks": ["Bahia (29)", "Brasil (1)"],
            "periodo_inicio": "202101",
            "periodo_fim": "202603",
            "nota_metodologica": "Séries reponderadas pelo IBGE com base no Censo Demográfico 2022; rendimentos reais deflacionados pelo IPCA a preços do trimestre mais recente.",
            "urls": queries,
        },
        "tabelas": {},
    }

    for key, url in queries.items():
        print(f"Fetching {key}...")
        raw = fetch_json(url)
        payload["tabelas"][key] = simplify_agregado(raw)

    OUT_FILE.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved -> {OUT_FILE} ({OUT_FILE.stat().st_size:,} bytes)")

    # Print quick summary for Salvador
    def annual_avg(series: dict[str, float | None], year: str) -> float | None:
        vals = [v for k, v in series.items() if k.startswith(year) and v is not None]
        return round(sum(vals) / len(vals), 2) if vals else None

    t4099 = payload["tabelas"]["t4099_desocupacao_subutilizacao"]
    t4094 = payload["tabelas"]["t4094_idade_forca_informalidade"]
    t5437 = payload["tabelas"]["t5437_rendimento_por_idade"]

    print("\n=== RESUMO ANUAL SALVADOR (Médias Trimestrais) ===")
    for geo_label, geo_key in [
        ("Salvador", "N6_2927408_Salvador (BA)"),
        ("Bahia", "N3_29_Bahia"),
        ("Brasil", "N1_1_Brasil"),
    ]:
        print(f"\n-- {geo_label} --")
        desoc = t4099["4099"]["series"]["total|Total"][geo_key]
        subut = t4099["4118"]["series"]["total|Total"][geo_key]
        infor = t4094["12466"]["series"]["95253|Total"][geo_key]
        renda = t5437["5933"]["series"]["95253|Total"][geo_key]
        for y in ["2021", "2022", "2023", "2024", "2025", "2026"]:
            print(
                f"  {y}: Desoc={annual_avg(desoc, y)}% | Subut={annual_avg(subut, y)}% | "
                f"Inform={annual_avg(infor, y)}% | RendaReal=R${annual_avg(renda, y)}"
            )

    print("\n=== SALVADOR POR GRUPO DE IDADE (Média 2025 e 2026Q3) ===")
    for cat_key in t4094["4099"]["series"]:
        d_s = t4094["4099"]["series"][cat_key].get("N6_2927408_Salvador (BA)", {})
        i_s = t4094["12466"]["series"][cat_key].get("N6_2927408_Salvador (BA)", {})
        r_s = t5437["5933"]["series"].get(cat_key, {}).get("N6_2927408_Salvador (BA)", {})
        print(
            f"  {cat_key:25s} | 2025 Desoc={annual_avg(d_s,'2025')}% Inf={annual_avg(i_s,'2025')}% Renda=R${annual_avg(r_s,'2025')} "
            f"| 2026Q3 Desoc={d_s.get('202603')}% Inf={i_s.get('202603')}% Renda=R${r_s.get('202603')}"
        )


if __name__ == "__main__":
    main()
