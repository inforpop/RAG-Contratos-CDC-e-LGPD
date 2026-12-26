"""RAG Contratos: CDC, LGPD e Lei do Inquilinato. Painel Flask com abas Clássica e Quântica."""
import os
import time

from flask import Flask, jsonify, render_template, request

from rag import pix, quantico
from rag.analise import TIPOS, analisar
from rag.base_leis import LEIS
from rag.busca import Busca
from rag.exemplos import EXEMPLOS
from rag.texto import ErroPDF, ler_pdf

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024
MAX_TEXTO = 400_000

PIX = {"chave": os.getenv("PIX_CHAVE", "inforpop@hotmail.com"), "valor": float(os.getenv("PIX_VALOR", "100.00")),
       "nome": os.getenv("PIX_NOME", "PEDRO PAULO RIBEIRO"), "cidade": os.getenv("PIX_CIDADE", "RIO DE JANEIRO")}
PIX["codigo"] = pix.payload(**PIX)
PIX["svg"] = pix.qr_svg(PIX["codigo"])
busca = Busca()


@app.after_request
def cabecalhos(r):
    r.headers["X-Content-Type-Options"] = "nosniff"
    r.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    if request.path.startswith("/api/"):
        r.headers["Cache-Control"] = "no-store"
    return r


@app.get("/")
def inicio():
    return render_template("index.html", pix=PIX, leis=LEIS, tipos=TIPOS, n_artigos=len(busca.docs), integra=busca.data_integra)


@app.get("/saude")
def saude():
    return jsonify(ok=True, artigos=len(busca.docs))


@app.get("/api/exemplo/<nome>")
def exemplo(nome):
    if nome not in EXEMPLOS:
        return jsonify(erro="Exemplo não encontrado."), 404
    return jsonify(texto=EXEMPLOS[nome])


def _refs(ids):
    return [{k: busca.por_id[i][k] for k in ("id", "lei", "artigo", "titulo", "resumo", "literal")} for i in ids]


@app.post("/api/consultar")
def consultar():
    d = request.get_json(silent=True) or {}
    texto = str(d.get("texto", "")).strip()[:4000]
    if len(texto) < 5:
        return jsonify(erro="Escreva uma pergunta ou cole uma cláusula."), 400
    modo = "quantica" if d.get("modo") == "quantica" else "classica"
    t0 = time.perf_counter()
    a = analisar(texto, d.get("tipo", "auto"), completo=False)
    leis = None if a["tipo"] == "outro" else a["tipo_info"]["leis"]
    classicos = busca.classica(texto, leis=leis)
    grover = None
    artigos = classicos
    if modo == "quantica":
        artigos, grover = busca.quantica(texto, leis=leis)
    for x in a["achados"]:
        x["refs"] = _refs(x["artigos"])
    return jsonify(modo=modo, analise=a, artigos=artigos, grover=grover, comparar=[x["id"] for x in classicos],
                   medicoes=quantico.MEDICOES, ms=round((time.perf_counter() - t0) * 1000))


@app.post("/api/analisar")
def analisar_contrato():
    t0 = time.perf_counter()
    arq = request.files.get("pdf")
    paginas, ocr, nome = None, False, "Texto colado"
    if arq and arq.filename:
        nome = arq.filename
        try:
            texto, paginas, ocr = ler_pdf(arq.read())      # lido em memória, nunca gravado em disco
        except ErroPDF as e:
            return jsonify(erro=str(e)), 400
    else:
        texto = request.form.get("texto", "").strip()
    if len(texto) < 40:
        return jsonify(erro="Anexe um PDF ou cole o texto do contrato (mínimo de 40 caracteres)."), 400
    if len(texto) > MAX_TEXTO:
        return jsonify(erro="O contrato é longo demais para uma única análise."), 400
    a = analisar(texto, request.form.get("tipo", "auto"))
    for x in a["achados"]:
        x["refs"] = _refs(x["artigos"])
    modo = "quantica" if request.form.get("modo") == "quantica" else "classica"
    grover = None
    if modo == "quantica":
        marcados = [i for i, c in enumerate(a["clausulas"]) if c["nivel"] in ("alta", "media")]
        grover = quantico.grover(marcados, len(a["clausulas"]))
        for x in a["achados"]:
            if x["trecho"]:
                arts, _ = busca.quantica(x["trecho"], k=2, leis=[x["lei"]])
                x["proximos"] = [{"id": r["id"], "lei": r["lei"], "artigo": r["artigo"], "titulo": r["titulo"], "pontos": r["pontos"]} for r in arts]
    return jsonify(modo=modo, nome=nome, paginas=paginas, ocr=ocr, analise=a, grover=grover,
                   ms=round((time.perf_counter() - t0) * 1000))


@app.errorhandler(413)
def grande(_):
    return jsonify(erro="O arquivo passa de 10 MB."), 413


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=False)
