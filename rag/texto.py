"""Normalização, divisão em cláusulas e leitura de PDF (tudo em memória)."""
import io
import re
import unicodedata

MAX_PAGINAS = 150
MAX_PAGINAS_OCR = 20


class ErroPDF(Exception):
    pass


def normalizar(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"(?<=\d)\.(?=\d{3}(?!\d))", "", t)      # 2.000,00 vira 2000,00: o ponto não encerra a frase
    return re.sub(r"\s+", " ", t.replace("º", "o").replace("ª", "a")).strip()


def ler_pdf(dados):
    """Devolve (texto, páginas, usou_ocr)."""
    from pypdf import PdfReader
    if b"%PDF" not in dados[:1024]:
        raise ErroPDF("O arquivo enviado não é um PDF válido.")
    try:
        leitor = PdfReader(io.BytesIO(dados))
        if leitor.is_encrypted and not leitor.decrypt(""):
            raise ErroPDF("O PDF está protegido por senha. Envie uma cópia sem senha.")
        n = len(leitor.pages)
        if n > MAX_PAGINAS:
            raise ErroPDF(f"O PDF tem {n} páginas. O limite é {MAX_PAGINAS}.")
        texto = "\n".join((p.extract_text() or "") for p in leitor.pages)
    except ErroPDF:
        raise
    except Exception:
        raise ErroPDF("Não foi possível ler o PDF. O arquivo pode estar corrompido.")
    if len(re.sub(r"\s", "", texto)) >= 40 * min(n, 3):
        return texto, n, False
    return _ocr(dados, n), n, True


def _ocr(dados, n):
    aviso = ("Este PDF parece ser digitalizado (só imagem). Instale o OCR no servidor "
             "(veja o README) ou cole o texto do contrato.")
    try:
        import pypdfium2
        import pytesseract
        idiomas = pytesseract.get_languages()
    except Exception:
        raise ErroPDF(aviso)
    if n > MAX_PAGINAS_OCR:
        raise ErroPDF(f"PDF digitalizado com {n} páginas. O limite para OCR é {MAX_PAGINAS_OCR}.")
    pdf = pypdfium2.PdfDocument(dados)
    lang = "por" if "por" in idiomas else "eng"
    texto = "\n".join(pytesseract.image_to_string(pdf[i].render(scale=2.5).to_pil(), lang=lang)
                      for i in range(n))
    if len(texto.strip()) < 40:
        raise ErroPDF("O OCR não encontrou texto legível neste PDF.")
    return texto


_INICIO = re.compile(
    r"^\s*((?:cl[aá]usula|CL[AÁ]USULA)\s+[^\s:.\-–—]+(?:\s+(?:primeira|segunda|terceira|quarta|quinta|sexta|"
    r"s[eé]tima|oitava|nona))?|\d{1,2}(?:\.\d{1,2}){0,2}\s*[.)\-–]?(?=\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ])|"
    r"par[aá]grafo\s+\S+)", re.I)


def dividir_clausulas(texto):
    """Divide o contrato em cláusulas; sem numeração, usa os parágrafos."""
    blocos, rotulo, atual = [], "Preâmbulo", []

    def fechar():
        corpo = re.sub(r"\s+", " ", " ".join(atual)).strip()
        if len(corpo) > 15:
            blocos.append({"rotulo": rotulo, "texto": corpo})

    for linha in texto.replace("\r", "").split("\n"):
        m = _INICIO.match(linha)
        if m:
            fechar()
            rotulo, atual = m.group(1).strip(" .)-–").capitalize(), [linha]
            if rotulo[0].isdigit():
                rotulo = "Item " + rotulo
        else:
            atual.append(linha)
    fechar()
    if len(blocos) <= 1:
        partes = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", texto)]
        partes = [p for p in partes if len(p) > 15]
        if len(partes) > 1:
            return [{"rotulo": f"Trecho {i}", "texto": p} for i, p in enumerate(partes, 1)]
        if blocos:
            blocos[0]["rotulo"] = "Texto informado"
    return blocos


def frases(texto):
    t = re.sub(r"\b(art|arts|inc|n|no|nº|dr|dra|sr|sra|ltda)\.", r"\1", texto, flags=re.I)
    return [f.strip() for f in re.split(r"(?<=[.;!?])\s+", t) if f.strip()]
