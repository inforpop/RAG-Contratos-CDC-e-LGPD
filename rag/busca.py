"""Recuperação dos artigos: TF-IDF (clássica) e estados quânticos via LSA (simulada)."""
import json
import re
from pathlib import Path

import numpy as np
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize

from . import quantico
from .base_leis import artigos
from .texto import normalizar

INTEGRA = Path(__file__).resolve().parent.parent / "dados" / "leis_integra.json"
PARADAS = set("a o as os de da do das dos e em no na nos nas um uma que se por para com sem ao aos ou ser sao foi pode podem "
              "meu minha seu sua este esta isso ele ela eu me qual quais como quando mais nao ja ha e sobre entre ate pelo pela".split())
SINONIMOS = {"inquilino": "locatario", "inquilina": "locatario", "proprietario": "locador", "dono": "locador", "senhorio": "locador",
             "alugueis": "aluguel", "adiantado": "antecipado", "whatsapp": "dados", "spam": "marketing", "nuvem": "exterior",
             "vazou": "vazamento", "vazaram": "vazamento", "loja": "fornecedor", "devolver": "devolucao", "desistir": "arrependimento"}


def _radical(p):
    p = SINONIMOS.get(p, p)
    for s in ("mente", "coes", "cao", "oes", "ais", "eis", "aria", "ario", "ada", "ado", "ida", "ido", "ar", "er", "ir", "as", "os", "es", "s", "a", "o", "e"):
        if p.endswith(s) and len(p) - len(s) >= 4:
            return p[: -len(s)]
    return p


def tokens(t):
    return [_radical(p) for p in re.findall(r"[a-z0-9]{2,}", normalizar(t)) if p not in PARADAS]


class Busca:
    def __init__(self):
        self.docs = artigos()
        self._juntar_integra()
        self.por_id = {d["id"]: d for d in self.docs}
        corpus = [" ".join([d["titulo"]] * 2 + [d["resumo"]] + [d["chaves"]] * 2 + [d["literal"][:3000]]) for d in self.docs]
        self.vet = TfidfVectorizer(analyzer=tokens, sublinear_tf=True)
        self.X = self.vet.fit_transform(corpus)
        dim = 2 ** quantico.QUBITS_DADOS
        self.svd = TruncatedSVD(n_components=dim, random_state=7).fit(self.X)
        self.E = normalize(self.svd.transform(self.X))

    def _juntar_integra(self):
        """Se atualizar_leis.py já rodou, acrescenta o texto literal e os artigos que faltam."""
        self.tem_integra = INTEGRA.exists()
        self.data_integra = None
        if not self.tem_integra:
            return
        dados = json.loads(INTEGRA.read_text(encoding="utf-8"))
        self.data_integra = dados.get("data")
        ids = {d["id"]: d for d in self.docs}
        for lei, arts in dados["leis"].items():
            for art, txt in arts.items():
                d = ids.get(f"{lei}-{art}")
                if d:
                    d["literal"] = txt
                else:
                    self.docs.append({"id": f"{lei}-{art}", "lei": lei, "artigo": art, "titulo": f"Artigo {art}",
                                      "resumo": "", "chaves": "", "literal": txt})

    def _montar(self, ordem, pontos, k, leis, minimo):
        saida = []
        for i in ordem:
            d = self.docs[i]
            if leis and d["lei"] not in leis or pontos[i] < minimo:
                continue
            saida.append({**d, "pontos": round(float(pontos[i]), 4), "pos": int(i)})
            if len(saida) == k:
                break
        return saida

    def classica(self, consulta, k=5, leis=None):
        s = (self.X @ self.vet.transform([consulta]).T).toarray().ravel()
        return self._montar(np.argsort(-s), s, k, leis, 0.06)

    def quantica(self, consulta, k=5, leis=None):
        v = self.svd.transform(self.vet.transform([consulta]))[0]
        norma = np.linalg.norm(v)
        if norma < 1e-9:
            return [], None
        f, p0 = quantico.teste_swap(v / norma, self.E)
        achados = self._montar(np.argsort(-f), f, k, leis, 0.04)
        g = quantico.grover([a["pos"] for a in achados], len(self.docs)) if achados else None
        return achados, g
