"""Baixa o texto literal das três leis no site do Planalto e grava em dados/leis_integra.json.

Uso: python atualizar_leis.py      (rode de novo quando a lei mudar e reinicie o app)
"""
import json
import re
import sys
import urllib.request
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

from rag.base_leis import LEIS

SAIDA = Path(__file__).parent / "dados" / "leis_integra.json"
MINIMO = {"CDC": 90, "LGPD": 50, "INQ": 70}
RISCADO = {"strike", "s", "del"}
VAZIAS = {"br", "img", "hr", "meta", "link", "input", "base", "col"}
BLOCO = {"p", "div", "tr", "br", "h1", "h2", "h3", "h4", "blockquote", "table"}


class Leitor(HTMLParser):
    """Extrai o texto ignorando o que foi revogado (aparece riscado no Planalto)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pilha, self.partes = [], []

    def handle_starttag(self, tag, attrs):
        if tag in BLOCO:
            self.partes.append("\n")
        if tag in VAZIAS:
            return
        estilo = (dict(attrs).get("style") or "").replace(" ", "").lower()
        self.pilha.append((tag, tag in RISCADO or "line-through" in estilo or tag in ("script", "style")))

    def handle_endtag(self, tag):
        for i in range(len(self.pilha) - 1, -1, -1):
            if self.pilha[i][0] == tag:
                # </p> não fecha um <strike> aberto antes dele; os demais níveis internos são descartados
                self.pilha.pop(i)
                break
        if tag in BLOCO:
            self.partes.append("\n")

    def handle_data(self, dado):
        if not any(oculto for _, oculto in self.pilha):
            self.partes.append(re.sub(r"\s+", " ", dado))


def extrair(html):
    leitor = Leitor()
    leitor.feed(html)
    linhas = [re.sub(r"\s+", " ", x).strip() for x in "".join(leitor.partes).split("\n")]
    arts, chave, ultimo = {}, None, 0
    for x in filter(None, linhas):
        m = re.match(r"^Art\s*\.?\s*(\d+)\s*[°ºo]?\s*(?:-\s*([A-Z])\b)?", x)
        if m and ultimo <= int(m.group(1)) <= ultimo + 8:     # ignora artigos de outras leis citados no texto
            ultimo = int(m.group(1))
            chave = m.group(1) + (f"-{m.group(2)}" if m.group(2) else "")
            arts[chave] = x
        elif chave and not re.match(r"^(T[ÍI]TULO|CAP[ÍI]TULO|SE[ÇC][ÃA]O|Se[çc][ãa]o|Brasília,)", x):
            arts[chave] += "\n" + x
    return arts


def baixar(url):
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (RAG-Contratos)"})
    with urllib.request.urlopen(pedido, timeout=60) as r:
        dados = r.read()
    try:
        return dados.decode("utf-8")
    except UnicodeDecodeError:
        return dados.decode("windows-1252", errors="replace")


def main():
    leis = {}
    for sigla, info in LEIS.items():
        print(f"Baixando {info['nome']}...")
        try:
            arts = extrair(baixar(info["url"]))
        except OSError as e:
            sys.exit(f"Falha ao baixar {info['url']}: {e}\nNada foi alterado.")
        if len(arts) < MINIMO[sigla]:
            sys.exit(f"Só {len(arts)} artigos reconhecidos em {sigla}. A página pode ter mudado. Nada foi alterado.")
        print(f"  {len(arts)} artigos")
        leis[sigla] = arts
    SAIDA.parent.mkdir(exist_ok=True)
    SAIDA.write_text(json.dumps({"data": date.today().strftime("%d/%m/%Y"), "leis": leis}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Gravado em {SAIDA}. Reinicie o app.")


if __name__ == "__main__":
    main()
