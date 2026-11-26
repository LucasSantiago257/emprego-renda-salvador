"""
ETL real de vagas de emprego em Salvador (BA):
- SIMM Salvador: API oficial da Prefeitura de Salvador (salvador.ba.gov.br/wp-json/wp/v2/posts)
- SineBahia (SETRE-BA): boletins diários publicados de Salvador (vagasnabahia.com.br/wp-json/wp/v2/posts)

Aplica Quality Gates (filtro geográfico estrito Salvador, deduplicação por cargo+fonte,
limpeza de caracteres, classificação setorial/especialidade com prioridade no título do cargo,
extração NLP de skills e cálculo de média salarial excluindo 'A combinar').
"""
import json
import re
import unicodedata
import urllib.request
from html import unescape
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / "data" / "vagas_salvador.json"
OUT_TS = ROOT / "data" / "vagas_data.ts"


def fetch_json(url: str) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (A3-Data-Salvador)"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8", errors="ignore"))


def strip_accents(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def norm_key(s: str) -> str:
    s = strip_accents(s).lower()
    s = re.sub(r"\([^)]*\)", "", s)
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    return s


def clean_cargo(s: str) -> str:
    s = re.sub(r"^[\]\[\)\(\-–—•*.,:;!\s]+", "", s)
    s = re.sub(r"\s+", " ", s).strip(" -–—:.")
    # Compact verbose SIMM/SineBahia parenthetical tags cleanly
    s = re.sub(r"\(\s*vaga\s+exclusiva\s+para\s+pcd\s+do\s+programa\s+simm\s+mulher\s*\)", "(PCD · SIMM Mulher)", s, flags=re.I)
    s = re.sub(r"\(\s*vaga\s+exclusiva\s+para\s+o?\s*programa\s+simm\s+mulher\s*\)", "(SIMM Mulher)", s, flags=re.I)
    s = re.sub(r"\(\s*vaga\s+exclusiva\s+para\s+pcd\s*\)", "(PCD)", s, flags=re.I)
    s = re.sub(r"\(\s*vaga\s+afirmativa\s+para\s+mulheres\s*\)", "(Afirmativa Mulheres)", s, flags=re.I)
    s = re.sub(r"\(\s*vaga\s+tempor[áa]ria\s+de\s+(\d+)\s+dias\s*\)", r"(Temporária \1d)", s, flags=re.I)
    s = re.sub(r"\(\s*simm\s+mulher\s*\)", "(SIMM Mulher)", s, flags=re.I)
    s = re.sub(r"\(\s*est[áa]gio\s*\)", "(Estágio)", s, flags=re.I)
    # Fix typo from source bulletin
    s = re.sub(r"sushisman", "Sushiman", s, flags=re.I)
    s = re.sub(r"escrituta[çc][ãa]o", "Escrituração", s, flags=re.I)

    acronyms = {"UTI", "PCD", "TI", "DP", "RH", "CNC", "CNH", "CAD", "CLT", "MEI", "NR", "SAC", "CFTV", "CRM", "SIMM", "PDV", "ERP", "SAP", "TOTVS"}
    small = {"de", "da", "do", "das", "dos", "e", "em", "para", "com", "ou", "a", "o", "na", "no", "por", "sem"}
    words = s.split(" ")
    out = []
    for i, w in enumerate(words):
        if w in ("·", "-", "–", "/"):
            out.append(w)
            continue
        lead = ""
        trail = ""
        core = w
        if core.startswith("("):
            lead = "("
            core = core[1:]
        if core.endswith(")"):
            trail = ")"
            core = core[:-1]
        up = core.upper()
        if up in acronyms or re.match(r"^NR-?\d+$", up):
            out.append(f"{lead}{up}{trail}")
        elif i > 0 and not lead and core.lower() in small:
            out.append(f"{lead}{core.lower()}{trail}")
        elif core.isupper() or core.islower():
            out.append(f"{lead}{core.capitalize()}{trail}")
        else:
            out.append(f"{lead}{core}{trail}")
    return " ".join(out)


def parse_salary(text: str) -> tuple[int | None, str]:
    t = text.replace("\xa0", " ")
    if re.search(r"a\s+combinar|não\s+informado|nao\s+informado", t, re.I):
        return None, "A combinar"
    nums = re.findall(r"(?:R\$\s*|aux[íi]lio:\s*)(\d{1,2}\.\d{3}(?:,\d{2})?|\d{3,5}(?:,\d{2})?)", t, re.I)
    if not nums:
        nums = re.findall(r"(\d{1,2}\.\d{3}(?:,\d{2})?)", t)
    vals = []
    for n in nums:
        v = float(n.replace(".", "").replace(",", "."))
        if 500 <= v <= 20000:
            vals.append(v)
    if not vals:
        return None, "A combinar"
    val = round(sum(vals) / len(vals))
    prefix = "Bolsa " if re.search(r"bolsa|est[áa]gio|aprendiz", t, re.I) else ""
    extra = " + com." if re.search(r"comiss[ãa]o", t, re.I) else ""
    return val, f"{prefix}R$ {val:,}".replace(",", ".") + extra


def classify_schooling(text: str, cargo: str) -> str:
    c = strip_accents(cargo).lower()
    r = strip_accents(text).lower()
    both = f"{c} {r}"
    if any(k in r for k in ["superior completo", "cursando superior", "superior em andamento", "superior incompleto", "graduacao"]) or any(k in c for k in ["analista", "arquivista", "coordenador", "enfermeiro", "farmaceutico", "engenheiro", "psicolog", "nutricionista", "estagio", "estagiario"]):
        if "tecnico de enfermagem" not in c and "tecnico em" not in c:
            return "Superior"
    if any(k in c for k in ["tecnico ", "eletrotecnico", "cadista", "projetista"]) or any(k in r for k in ["curso tecnico", "ensino tecnico", "nivel tecnico", "coren", "crt", "crea"]):
        return "Técnico"
    if any(k in r for k in ["ensino medio", "medio completo", "medio incompleto", "2o grau"]) or "aprendiz" in both:
        return "Médio"
    if any(k in r for k in ["fundamental", "alfabetizado", "1o grau"]):
        return "Fundamental"
    return "Médio"


def classify_experience(text: str, cargo: str) -> tuple[str, bool]:
    both = strip_accents(f"{cargo} {text}").lower()
    if "aprendiz" in both:
        return "Sem exp. (Aprendiz)", True
    if "estagio" in both or "estagiario" in both:
        return "Sem exp. (Estágio)", True
    if any(k in both for k in ["com ou sem experiencia", "aceita candidatos com ou sem", "desejavel experiencia", "nao e necessaria experiencia", "nao exige experiencia", "sem experiencia", "primeiro emprego"]):
        if "com ou sem" in both:
            return "Com ou sem exp.", True
        return "Sem experiência", True
    m = re.search(r"(\d+|seis|tres|dois|um|doze)\s*mes(?:es)?", both)
    if m:
        raw = m.group(1)
        word_map = {"um": "1", "dois": "2", "tres": "3", "seis": "6", "doze": "12"}
        num = word_map[raw] if raw in word_map else str(int(raw))
        suffix = " CTPS" if ("carteira" in both or "ctps" in both) else ""
        return f"{num} meses{suffix}", False
    if "1 ano" in both or "um ano" in both:
        return "12 meses CTPS", False
    if "experiencia" in both:
        return "6 meses CTPS", False
    return "Sem experiência", True


def classify_sector_and_specialty(cargo: str, reqs: str) -> tuple[str, str]:
    # Prioritize cargo title so incidental words in requirements don't misclassify!
    c = strip_accents(cargo).lower()
    r = strip_accents(reqs).lower()

    def match_rules(s: str) -> tuple[str, str] | None:
        if any(k in s for k in ["enferm", "cuidador", "fisioterap", "nutricion", "odont", "laborator", "radiolog", "biomedic", "ambulancia", "saude", "coren"]):
            return "Saúde", "Assistência & Enfermagem"
        if any(k in s for k in ["farmac", "drogaria"]):
            return "Comércio", "Farmácia & Saúde"
        if any(k in s for k in ["cozinha", "cozinheir", "garcom", "barman", "camareira", "sushiman", "pizzaiolo", "copeiro", "saladeiro", "chapeiro", "maitre", "restaurante", "lanchonete", "confeiteir", "padeir", "churrasqueir", "copeira", "cumim", "auxiliar de padaria"]):
            return "Serviços", "Alimentação & Turismo"
        if any(k in s for k in ["telemarketing", "call center", "contact center", "operador de cobranca"]):
            return "Serviços", "Contact Center"
        if any(k in s for k in ["pedreiro", "carpinteiro", "armador", "servente", "obras", "construcao", "azulej", "gesseir", "pintor", "encanador", "hidraulic", "cadista", "projetista", "topograf", "mestre de obras", "motoniveladora", "retroescavadeira", "escavadeira", "betoneira", "andaime", "sinaleiro", "calceteiro", "impermeabiliz", "eletricista predial"]):
            return "Construção Civil", "Obras & Infraestrutura"
        if any(k in s for k in ["motorista", "empilhadeira", "logistica", "estoqu", "carga e descarga", "armazen", "expedicao", "conferente", "entregador", "motoboy", "motociclista", "caminhao", "furgao", "almoxarif", "separador", "deposito", "carreteiro", "bitrem", "guincho", "fiel de deposito"]):
            return "Logística", "Transporte & Estoque"
        if any(k in s for k in ["mecanico", "eletricista", "eletrotecnico", "automot", "torneiro", "caldeireiro", "manutencao", "producao", "usinagem", "refrigeracao", "ar condicionado", "soldador", "serralheiro", "borracheiro", "funileiro", "lantern", "montador", "tecnico em eletro", "telecom", "instalador", "maquinas", "operador industrial", "operador de maquina", "marceneiro", "estofador", "vidraceiro"]):
            return "Indústria", "Manutenção & Técnica"
        if any(k in s for k in ["vendedor", "vendas", "caixa", "operador de loja", "repositor", "acougue", "magarefe", "promotor", "balconista", "atendente de loja", "supermercado", "consultor comercial", "gerente de loja", "fiscal de loja", "hortifruti", "peixeiro", "atendente de padaria", "optico"]):
            if any(k in s for k in ["acougue", "magarefe", "peixeiro", "hortifruti"]):
                return "Comércio", "Alimentos & Varejo"
            return "Comércio", "Vendas & Varejo"
        if any(k in s for k in ["portaria", "porteiro", "vigilante", "limpeza", "zelador", "servicos gerais", "jardineiro", "faxineir", "controlador de acesso", "asg", "lavador", "copeiro", "auxiliar de servicos"]):
            return "Serviços", "Portaria & Facilities"
        if any(k in s for k in ["administrativ", "financeiro", "contab", "recursos humanos", "departamento pessoal", "fiscal", "arquivista", "recepcionista", "secretaria", "assistente", "analista", "coordenador", "marketing", "suporte", "informatica", "comprador", "faturamento", "estagio", "aprendiz", "seguranca do trabalho", "rh"]):
            return "Serviços", "Admin, RH & Finanças"
        return None

    return match_rules(c) or match_rules(r) or ("Serviços", "Atendimento & Apoio")


def extract_skills(reqs: str) -> str:
    r = strip_accents(reqs).lower()
    tags = []
    checks = [
        ("coren", "COREN ativo"),
        ("crp", "CRP ativo"),
        ("cnh categoria e", "CNH E"),
        ("cnh e", "CNH E"),
        ("cnh categoria d", "CNH D"),
        ("cnh d", "CNH D"),
        ("cnh categoria b", "CNH B"),
        ("cnh b", "CNH B"),
        ("cnh a", "CNH A"),
        ("ear", "EAR"),
        ("nr-10", "NR-10"),
        ("nr 10", "NR-10"),
        ("nr-11", "NR-11"),
        ("nr 11", "NR-11"),
        ("nr-35", "NR-35"),
        ("nr 35", "NR-35"),
        ("excel", "Excel"),
        ("office", "Pacote Office"),
        ("informatica", "Informática"),
        ("totvs", "TOTVS"),
        ("autocad", "AutoCAD"),
        ("empilhadeira", "Curso Empilhadeira"),
        ("ingles", "Inglês"),
        ("escala", "Escala/turnos"),
        ("fechamento", "Turno fechamento"),
        ("viajar", "Disp. viagens"),
        ("pcd", "Exclusiva PCD"),
        ("deficiencia", "Exclusiva PCD"),
        ("aprendiz", "Lei Aprendizagem"),
        ("temporaria", "Temporária"),
        ("diccao", "Boa dicção"),
        ("atendimento", "Atendimento público"),
        ("vendas", "Vendas/metas"),
        ("logistica", "Rotinas logística"),
        ("seguranca do trabalho", "Reg. MTE"),
        ("tributaria", "Leg. tributária"),
        ("departamento pessoal", "Rotinas DP"),
        ("reservista", "Reservista"),
    ]
    for needle, label in checks:
        if needle in r and label not in tags:
            tags.append(label)
        if len(tags) >= 3:
            break
    if not tags:
        return "Disponibilidade / rotina do cargo"
    return " · ".join(tags)


def parse_simm_posts() -> list[dict]:
    posts = fetch_json("https://salvador.ba.gov.br/wp-json/wp/v2/posts?search=simm+oferece+vagas&per_page=8")
    items = []
    for p in posts:
        date_str = p["date"][:10]
        html = p["content"]["rendered"]
        paras = [re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", b))).strip() for b in re.findall(r"<p[^>]*>(.*?)</p>", html, re.S)]
        paras = [x for x in paras if x]
        start = 0
        for idx, line in enumerate(paras):
            if line.strip().upper() in ("VAGAS", "VAGAS:") or line.strip().upper().startswith("CONFIRA AS VAGAS"):
                start = idx + 1
                break
        i = start
        while i < len(paras):
            line = paras[i]
            if (
                not re.match(r"^(Requisitos|Sal[áa]rio|Vagas|Local|Benef[íi]cios|Observa)", line, re.I)
                and len(line) <= 85
                and i + 1 < len(paras)
                and re.match(r"^(Requisitos|Sal[áa]rio)", paras[i + 1], re.I)
            ):
                cargo = clean_cargo(line)
                reqs = ""
                sal_line = ""
                qtd = 1
                j = i + 1
                while j < len(paras) and j <= i + 5:
                    lj = paras[j]
                    if re.match(r"^Requisitos", lj, re.I):
                        reqs += " " + lj
                    elif re.match(r"^Sal[áa]rio|^Bolsa", lj, re.I):
                        sal_line = lj
                    elif re.match(r"^Vagas?\s*:", lj, re.I):
                        mq = re.search(r"(\d+)", lj)
                        if mq:
                            qtd = int(mq.group(1))
                        j += 1
                        break
                    else:
                        break
                    j += 1
                if cargo and (reqs or sal_line):
                    sal_val, sal_fmt = parse_salary(sal_line)
                    esc = classify_schooling(reqs, cargo)
                    exp_lbl, sem_exp = classify_experience(reqs, cargo)
                    setor, espec = classify_sector_and_specialty(cargo, reqs)
                    items.append({
                        "cargo": cargo,
                        "fonte": "SIMM Salvador",
                        "setor": setor,
                        "especialidade": espec,
                        "escolaridade": esc,
                        "experiencia": exp_lbl,
                        "aceitaSemExp": sem_exp,
                        "salario": sal_val,
                        "faixaSalarial": sal_fmt,
                        "qtdVagas": qtd,
                        "skills": extract_skills(reqs),
                        "dataBoletim": date_str,
                        "urlFonte": p["link"],
                    })
                i = j
            else:
                i += 1
    return items


def parse_sinebahia_posts() -> list[dict]:
    posts = fetch_json("https://www.vagasnabahia.com.br/wp-json/wp/v2/posts?search=sinebahia+salvador&per_page=8")
    items = []
    non_ssa_header = re.compile(
        r"^(?:VAGAS\s+(?:PARA|EM|DE|DO)\s+)?(INTERIOR|LAURO\s+DE\s+FREITAS|CAMA[ÇC]ARI|FEIRA\s+DE\s+SANTANA|SIM[ÕO]ES\s+FILHO|DIAS\s+D.?[ÁA]VILA|CANDEIAS|ALAGOINHAS|ILH[ÉE]US|ITABUNA|VIT[ÓO]RIA\s+DA\s+CONQUISTA|JUAZEIRO|BARREIRAS|TEIXEIRA\s+DE\s+FREITAS|SANTO\s+ANT[ÔO]NIO|PAULO\s+AFONSO|PORTO\s+SEGURO|EUN[ÁA]POLIS|JEQUI[ÉE]|GUANAMBI|SERRINHA|VALEN[ÇC]A|JACOBINA|IREC[ÊE]|BRUMADO|MATA\s+DE\s+S[ÃA]O\s+JO[ÃA]O|POJUCA|CRUZ\s+DAS\s+ALMAS|SENHOR\s+DO\s+BONFIM|LU[ÍI]S\s+EDUARDO|CONGONHAS)\b",
        re.I,
    )
    for p in posts:
        if "sinebahia" not in strip_accents(p["title"]["rendered"]).lower():
            continue
        date_str = p["date"][:10]
        raw = unescape(re.sub(r"</?(p|br|li|div|h[1-6])[^>]*>", "\n", p["content"]["rendered"]))
        raw = re.sub(r"<[^>]+>", "", raw)
        lines = [re.sub(r"\s+", " ", l).strip() for l in raw.splitlines() if l.strip()]

        in_salvador = False
        salvador_lines = []
        for l in lines:
            if any(skip in l for skip in ["adsbygoogle", "Siga o", "WhatsApp", "Instagram", "Leia também"]):
                continue
            # Explicitly detect Salvador section header
            if re.search(r"VAGAS\s+(?:DE|EM|PARA)\s+SALVADOR|^SALVADOR\b", l, re.I) and len(l) < 95:
                in_salvador = True
                continue
            # Detect any non-Salvador city section header
            if non_ssa_header.match(l) and len(l) < 85:
                in_salvador = False
                continue
            if in_salvador:
                salvador_lines.append(l)

        buf: list[str] = []
        for l in salvador_lines:
            mq = re.match(r"^(\d{1,3})\s+VAGAS?\b", l, re.I)
            if mq:
                qtd = int(mq.group(1))
                while buf and (
                    len(buf[0]) > 80
                    or re.match(r"^(EXCLUSIVA|VAGAS\s|CONFIRA|ATEN[ÇC][ÃA]O|COMO\s+SE|DOCUMENT|OS\s+INTERESS|A\s+UNIDADE|PARA\s+SE|ENDERE[ÇC]O|HOR[ÁA]RIO|SINEBAHIA)", buf[0], re.I)
                ):
                    buf.pop(0)
                if len(buf) >= 2:
                    cargo_idx = 0
                    for idx, bl in enumerate(buf):
                        if len(bl) <= 75 and not re.match(r"^(Ensino|Superior|Cursando|Fundamental|M[ée]dio|Experi[êe]ncia|N[ãa]o\s+exige|Sal[áa]rio|Bolsa|Disponibilidade|Possuir|CNH|Sexo|Vaga\s+exclusiva)", bl, re.I):
                            cargo_idx = idx
                            break
                    cargo_raw = buf[cargo_idx]
                    rest = buf[cargo_idx + 1 :]
                    rest_text = " ".join(rest)
                    # Reject out-of-state or non-Salvador specific vacancies
                    if re.search(r"congonhas|minas gerais|unidade de cama[çc]ari|trabalhar em feira|trabalhar em cama[çc]ari|trabalhar em sim[õo]es filho", f"{cargo_raw} {rest_text}", re.I) and "salvador" not in rest_text.lower():
                        buf = []
                        continue
                    if non_ssa_header.search(cargo_raw) or re.match(r"^vagas\s+para\b", cargo_raw, re.I):
                        buf = []
                        continue
                    if len(cargo_raw) <= 75 and not re.match(r"^(Sal[áa]rio|Bolsa|Ensino|Experi|Requisitos)", cargo_raw, re.I):
                        cargo = clean_cargo(cargo_raw)
                        sal_line = " ".join(x for x in rest if re.search(r"sal[áa]rio|bolsa|R\$", x, re.I))
                        sal_val, sal_fmt = parse_salary(sal_line or rest_text)
                        esc = classify_schooling(rest_text, cargo)
                        exp_lbl, sem_exp = classify_experience(rest_text, cargo)
                        setor, espec = classify_sector_and_specialty(cargo, rest_text)
                        items.append({
                            "cargo": cargo,
                            "fonte": "SineBahia",
                            "setor": setor,
                            "especialidade": espec,
                            "escolaridade": esc,
                            "experiencia": exp_lbl,
                            "aceitaSemExp": sem_exp,
                            "salario": sal_val,
                            "faixaSalarial": sal_fmt,
                            "qtdVagas": qtd,
                            "skills": extract_skills(rest_text),
                            "dataBoletim": date_str,
                            "urlFonte": p["link"],
                        })
                buf = []
            else:
                buf.append(l)
                if len(buf) > 12:
                    buf = buf[-10:]
    return items


def main() -> None:
    print("Fetching SIMM Salvador official WP API...")
    simm = parse_simm_posts()
    print(f"  SIMM raw rows: {len(simm)}")

    print("Fetching SineBahia Salvador bulletins...")
    sine = parse_sinebahia_posts()
    print(f"  SineBahia raw rows: {len(sine)}")

    # Deduplicate cleanly by (fonte, canonical_cargo_base, aceitaSemExp) keeping best info (salary present + newest + max qtd)
    dedup: dict[tuple, dict] = {}
    for item in sine + simm:
        cn = norm_key(item["cargo"])
        if (
            len(cn) < 4
            or item["cargo"][0].isdigit()
            or any(bad in cn for bad in ["http", "salvador digital", "atendimento", "vagas para", "vagas de", "sinebahia", "simm oferece", "inscricoes", "documentos", "feira do trabalhador"])
        ):
            continue
        key = (item["fonte"], cn, item["aceitaSemExp"])
        if key not in dedup:
            dedup[key] = item
        else:
            prev = dedup[key]
            # Prefer row with explicit salary, otherwise newer, and keep highest qtdVagas
            prev_score = (prev["salario"] is not None, prev["dataBoletim"], prev["qtdVagas"])
            curr_score = (item["salario"] is not None, item["dataBoletim"], item["qtdVagas"])
            if curr_score > prev_score:
                item["qtdVagas"] = max(item["qtdVagas"], prev["qtdVagas"])
                dedup[key] = item
            else:
                prev["qtdVagas"] = max(prev["qtdVagas"], item["qtdVagas"])

    final_list = sorted(
        dedup.values(),
        key=lambda x: (x["salario"] is None, -(x["salario"] or 0), -x["qtdVagas"], x["cargo"]),
    )

    for idx, row in enumerate(final_list, 1):
        row["id"] = idx

    sine_count = sum(1 for x in final_list if x["fonte"] == "SineBahia")
    simm_count = sum(1 for x in final_list if x["fonte"] == "SIMM Salvador")
    total_postos = sum(x["qtdVagas"] for x in final_list)
    with_sal = [x["salario"] for x in final_list if x["salario"] is not None]
    sem_exp_n = sum(1 for x in final_list if x["aceitaSemExp"])
    sal_com = [x["salario"] for x in final_list if x["salario"] is not None and not x["aceitaSemExp"]]
    sal_sem = [x["salario"] for x in final_list if x["salario"] is not None and x["aceitaSemExp"]]

    print(f"\n=== EXTRAÇÃO HIGIENIZADA — SALVADOR (BA) ===")
    print(f"  Perfis únicos (linhas): {len(final_list)} (SineBahia={sine_count}, SIMM={simm_count})")
    print(f"  Total de postos abertos somados: {total_postos}")
    print(f"  Com salário informado: {len(with_sal)} | Média geral: R$ {round(sum(with_sal)/len(with_sal))}")
    print(f"  Salário médio c/ exp.: R$ {round(sum(sal_com)/len(sal_com))} | sem exp.: R$ {round(sum(sal_sem)/len(sal_sem))}")
    print(f"  Aceitam sem experiência: {sem_exp_n} ({round(sem_exp_n/len(final_list)*100, 1)}%) | Exigem exp.: {len(final_list)-sem_exp_n} ({round((len(final_list)-sem_exp_n)/len(final_list)*100, 1)}%)")

    sec_counts: dict[str, int] = {}
    esc_counts: dict[str, int] = {}
    for x in final_list:
        sec_counts[x["setor"]] = sec_counts.get(x["setor"], 0) + 1
        esc_counts[x["escolaridade"]] = esc_counts.get(x["escolaridade"], 0) + 1
    print("  Por setor:", sec_counts)
    print("  Por escolaridade:", esc_counts)

    payload = {
        "metadata": {
            "titulo": "Base Real de Vagas — SineBahia (SETRE-BA) e SIMM Salvador (Prefeitura/SEMDEC)",
            "municipio": "Salvador - BA (IBGE 2927408)",
            "total_perfis_unicos": len(final_list),
            "total_postos_abertos": total_postos,
            "perfis_sinebahia": sine_count,
            "perfis_simm": simm_count,
            "fontes": [
                "Prefeitura de Salvador — SIMM (https://salvador.ba.gov.br/wp-json/wp/v2/posts)",
                "SineBahia / SETRE-BA — Boletins Diários Salvador (nov/2026)",
            ],
            "nota_metodologica": "Vagas reais de Salvador extraídas, filtradas geograficamente e deduplicadas via pipeline Python ETL (out–nov/2026). Cargos 'A combinar' são excluídos do cálculo da média salarial.",
        },
        "vagas": final_list,
    }

    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    ts = (
        "// Auto-generated by scripts/fetch_vagas_salvador.py from real SIMM Salvador & SineBahia bulletins\n"
        "import rawVagas from './vagas_salvador.json'\n\n"
        "export interface VagaSalvador {\n"
        "  id: number\n"
        "  cargo: string\n"
        "  fonte: string\n"
        "  setor: string\n"
        "  especialidade: string\n"
        "  escolaridade: string\n"
        "  experiencia: string\n"
        "  aceitaSemExp: boolean\n"
        "  salario: number | null\n"
        "  faixaSalarial: string\n"
        "  qtdVagas: number\n"
        "  skills: string\n"
        "  dataBoletim: string\n"
        "  urlFonte: string\n"
        "}\n\n"
        "export const vagasSalvador: VagaSalvador[] = rawVagas.vagas as VagaSalvador[]\n"
        "export const vagasMeta = rawVagas.metadata\n"
    )
    OUT_TS.write_text(ts, encoding="utf-8")
    print(f"Saved -> {OUT_JSON} & {OUT_TS}")


if __name__ == "__main__":
    main()
