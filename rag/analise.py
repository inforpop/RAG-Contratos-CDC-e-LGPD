"""Identifica o tipo de contrato, aplica as regras e monta o parecer automático."""
import re

from .regras import N, R, numero
from .texto import dividir_clausulas, frases, normalizar

TIPOS = {
    "locacao": {"nome": "Locação de imóvel urbano", "icone": "🏠", "leis": ["INQ", "LGPD"],
                "nota": "O STJ entende que o CDC não se aplica à relação entre locador e locatário regida pela Lei nº 8.245/1991. "
                        "Por isso, o aluguel é conferido pela Lei do Inquilinato e pela LGPD. O CDC pode valer na relação com a imobiliária."},
    "consumo": {"nome": "Relação de consumo", "icone": "🛒", "leis": ["CDC", "LGPD"],
                "nota": "Conferido pelo CDC e pela LGPD. O CDC pressupõe um fornecedor e um consumidor destinatário final."},
    "outro": {"nome": "Outro contrato ou não identificado", "icone": "📄", "leis": ["CDC", "LGPD"],
              "nota": "Não foi possível confirmar uma relação de consumo. Os apontamentos do CDC só valem se houver fornecedor e "
                      "consumidor destinatário final. Contratos entre empresas e de trabalho seguem outras leis."},
}

_LOC = r"\b(locador[a]?|locatari[oa]|inquilin[oa]s?|aluguel|alugueis|lei do inquilinato|8\.?245|fiador[a]?|sublocacao|despejo)\b"
_NLOC = r"(locacao|aluguel|alugar|locar)( de)?( um| uma| o| a)? (veiculo|carro|automove|equipamento|maquina|moto|roupa|traje|brinquedo|som|software)"
_CON = r"\b(consumidor|contratada|fornecedor[a]?|prestacao de servicos?|mensalidade|loja|academia|cliente|comprador|compra|plano|curso|assinatura|internet|banco|emprestimo|garantia|produto|reembolso)\b"
_OUT = r"\b(clt|empregad[oa]r?|jornada de trabalho|socio|quotas sociais|contrato social|estagiari[oa]|franquead)\b"


def detectar_tipo(texto):
    t = normalizar(texto)
    loc, con, out = (len(re.findall(p, t)) for p in (_LOC, _CON, _OUT))
    if re.search(_NLOC, t):
        return "consumo"
    if loc and loc >= con:
        return "locacao"
    if con and con > out:
        return "consumo"
    return "outro"


def _achado(r, i, clausula, trecho):
    return {"regra": r["id"], "nivel": r["nivel"], "lei": r["artigos"][0].split("-")[0], "titulo": r["titulo"],
            "artigos": r["artigos"], "clausula": clausula, "indice": i, "trecho": trecho[:420],
            "motivo": r["motivo"], "ajuste": r["ajuste"]}


def _doc(id, nivel, titulo, artigos, motivo, ajuste, i=None, clausula="Contrato inteiro", trecho=""):
    return _achado(dict(id=id, nivel=nivel, titulo=titulo, artigos=artigos, motivo=motivo, ajuste=ajuste), i, clausula, trecho)


_NEG = r"(vedad|proibid|nao (podera|pode|sera|e permitid|havera|exig)|dispens|sem (exig|fiador|caucao))"
GARANTIAS = [("fiança", r"\b(fiador(a|es)?|fianca)\b"), ("caução", r"\b(caucao|deposito[- ]caucao)\b"),
             ("seguro-fiança", r"seguro[- ](de )?fianca"), ("cessão fiduciária", r"cessao fiduciaria")]


def _numericas(i, c, tipo, achados):
    for f in frases(c["texto"]):
        n = normalizar(f)
        if tipo == "locacao":
            for m in re.finditer(r"(?:caucao|deposito)[^.;]{0,90}?" + N + r"(?: \(\w+\))? (?:meses|alugue(?:l|is))", n):
                q = numero(m.group(1))
                if q > 3 and not re.search(_NEG, n):
                    achados.append(_doc("inq-caucao", "alta", f"Caução de {q} aluguéis", ["INQ-38"],
                                        "A caução em dinheiro não pode passar de três meses de aluguel.",
                                        "Reduza para até três aluguéis, depositados em poupança.", i, c["rotulo"], f))
                    break
        else:
            m = re.search(r"multa[^.;]{0,80}?(\d{1,2}(?:[.,]\d+)?) ?%", n)
            atraso = re.search(r"(atras|mora\b|moratoria|inadimpl|falta de pagamento|vencimento)", n)
            if m and atraso and float(m.group(1).replace(",", ".")) > 2:
                achados.append(_doc("cdc-multa", "alta", f"Multa por atraso de {m.group(1)}%", ["CDC-52"],
                                    "Nas relações de consumo com crédito ou financiamento, a multa por atraso é limitada a 2% da prestação. "
                                    "Os tribunais costumam aplicar o mesmo teto a outros contratos de consumo.",
                                    "Reduza a multa por atraso para até 2%.", i, c["rotulo"], f))
            m = re.search(r"(fidelidade|permanencia minima)[^.;]{0,60}?" + N + r"(?: \(\w+\))? meses", n)
            if m and numero(m.group(2)) > 12:
                achados.append(_doc("cdc-fidelidade", "media", f"Fidelidade de {m.group(2)} meses", ["CDC-51", "CDC-6"],
                                    "Fidelidade longa pode criar desvantagem exagerada, sobretudo sem benefício em troca.",
                                    "Prefira até 12 meses, com benefício real e multa proporcional ao tempo restante.", i, c["rotulo"], f))


def _documento(clausulas, tipo, achados, completo):
    todo = normalizar(" ".join(c["texto"] for c in clausulas))
    if tipo == "locacao":
        usadas = {}
        for i, c in enumerate(clausulas):
            for f in frases(c["texto"]):
                n = normalizar(f)
                if re.search(_NEG, n):
                    continue
                sem_seguro = re.sub(r"seguro[- ](de )?fianca", " ", n)
                for nome, p in GARANTIAS:
                    if re.search(p, n if nome == "seguro-fiança" else sem_seguro):
                        usadas.setdefault(nome, (i, c["rotulo"], f))
        temporada = "temporada" in todo
        if len(usadas) > 1 and not re.search(r"\b(uma das|escolh\w+ (entre|uma)|apenas uma)\b", todo):
            i, rot, _ = list(usadas.values())[-1]
            achados.append(_doc("inq-garantia-dupla", "alta", "Mais de uma garantia: " + " e ".join(usadas), ["INQ-37", "INQ-43"],
                                "É nula a exigência de mais de uma modalidade de garantia no mesmo contrato de locação.",
                                "Escolha apenas uma garantia.", i, rot, " … ".join(dict.fromkeys(v[2] for v in usadas.values()))))
        for i, c in enumerate(clausulas):
            for f in frases(c["texto"]):
                n = normalizar(f)
                if re.search(r"(alugue(l|is)|pagamento)[^.;]{0,80}(antecipad|adiantad)", n) and not temporada \
                        and not re.search(_NEG + r"|(devolu|rescis|desocup)", n):
                    achados.append(_doc("inq-antecipado", "alta" if usadas else "media", "Aluguel antecipado", ["INQ-20", "INQ-42"],
                                        "O aluguel só pode ser cobrado antecipado se a locação não tiver garantia ou for de temporada."
                                        + (" Este texto menciona garantia." if usadas else ""),
                                        "Cobre o aluguel após o mês vencido ou retire a garantia.", i, c["rotulo"], f))
        m = re.search(r"prazo[^.;]{0,60}?" + N + r"(?: \([\w ]+\))? meses", todo)
        if m and numero(m.group(1)) < 30 and "residencia" in todo and "nao residencia" not in todo and not temporada:
            achados.append(_doc("inq-prazo", "info", f"Prazo residencial de {m.group(1)} meses", ["INQ-47", "INQ-46"],
                                "O prazo é válido. Porém, com menos de 30 meses, a locação se prorroga automaticamente e o locador só retoma nas hipóteses legais.",
                                "Se o locador quiser encerrar no fim do prazo, use 30 meses ou mais."))
        if completo and "vistoria" not in todo:
            achados.append(_doc("inq-vistoria", "media", "Não menciona vistoria ou descrição do imóvel", ["INQ-22", "INQ-23"],
                                "Sem registro do estado do imóvel, é difícil provar danos na devolução.",
                                "Anexe laudo de vistoria com fotos, assinado pelas partes."))
    if completo and re.search(r"\b(cpf|rg|dados pessoais|e-?mail|telefone|biometri\w+)\b", todo):
        tem = bool(re.search(r"(dados pessoais|lgpd|13\.?709|privacidade)", todo))
        if not tem:
            achados.append(_doc("lgpd-ausente", "media", "Coleta dados pessoais sem cláusula de privacidade", ["LGPD-9", "LGPD-6"],
                                "O contrato usa dados pessoais, mas não informa finalidade, duração nem direitos. A lei exige a informação, que também pode estar em aviso separado.",
                                "Inclua cláusula de proteção de dados ou indique o aviso de privacidade."))
        else:
            faltas = [nome for nome, p in [
                ("finalidade", r"(finalidade|para fins de|exclusivamente para)"),
                ("direitos do titular", r"(direitos? do titular|revoga|solicitar[^.;]{0,40}(acesso|correcao|exclusao|eliminacao)|art\w* 18)"),
                ("contato ou encarregado", r"(encarregad|\bdpo\b|canal de|pelo e-?mail|@)"),
                ("prazo de guarda", r"(prazo de (guarda|retencao)|eliminad|eliminacao|apos o termino|pelo prazo)"),
                ("segurança", r"(medidas (tecnicas|de seguranca)|seguranca da informacao|medidas de protecao)")] if not re.search(p, todo)]
            if faltas:
                achados.append(_doc("lgpd-lacunas", "media", "Cláusula de dados incompleta", ["LGPD-9", "LGPD-18"],
                                    "Não foi encontrada menção a: " + ", ".join(faltas) + ".",
                                    "Complete a cláusula ou remeta a um aviso de privacidade que traga esses pontos."))


def analisar(texto, tipo="auto", completo=True):
    if tipo not in TIPOS:
        tipo = detectar_tipo(texto)
    clausulas = dividir_clausulas(texto)
    achados = []
    for i, c in enumerate(clausulas):
        fr = [(f, normalizar(f)) for f in frases(c["texto"])]
        for r in R:
            if r["contexto"] == "consumo" and tipo == "locacao" or r["contexto"] == "locacao" and tipo != "locacao":
                continue
            for f, n in fr:
                if r["padrao"].search(n) and not (r["exceto"] and r["exceto"].search(n)):
                    achados.append(_achado(r, i, c["rotulo"], f))
                    break
        _numericas(i, c, tipo, achados)
    _documento(clausulas, tipo, achados, completo)
    ordem = {"alta": 0, "media": 1, "info": 2}
    achados.sort(key=lambda a: (ordem[a["nivel"]], a["indice"] if a["indice"] is not None else 999))

    leis = {}
    for lei in ("CDC", "LGPD", "INQ"):
        do = [a for a in achados if a["lei"] == lei]
        alta, media = (sum(a["nivel"] == k for a in do) for k in ("alta", "media"))
        aplica = lei in TIPOS[tipo]["leis"]
        leis[lei] = {"aplica": aplica, "alta": alta, "media": media,
                     "status": "nao_aplica" if not aplica else "desacordo" if alta else "atencao" if media else "sem_indicios"}
    alta = sum(a["nivel"] == "alta" for a in achados)
    media = sum(a["nivel"] == "media" for a in achados)
    mapa = []
    for i, c in enumerate(clausulas):
        ns = [a["nivel"] for a in achados if a["indice"] == i]
        mapa.append({"rotulo": c["rotulo"], "nivel": min(ns, key=ordem.get) if ns else "ok"})
    return {"tipo": tipo, "tipo_info": TIPOS[tipo], "achados": achados, "leis": leis, "clausulas": mapa,
            "totais": {"clausulas": len(clausulas), "alta": alta, "media": media},
            "veredito": "desacordo" if alta else "atencao" if media else "sem_indicios"}
