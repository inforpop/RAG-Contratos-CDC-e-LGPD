"""Rode com: python -m unittest testes.teste_app"""
import io
import unittest

import app as A
from atualizar_leis import extrair
from rag import pix, quantico
from rag.analise import analisar
from rag.base_leis import artigos
from rag.exemplos import EXEMPLOS
from rag.regras import R

ids = lambda t, tipo="auto", c=False: {x["regra"] for x in analisar(t, tipo, c)["achados"]}


class Regras(unittest.TestCase):
    def test_referencias_existem(self):
        base = {a["id"] for a in artigos()}
        for r in R:
            self.assertTrue(set(r["artigos"]) <= base, r["id"])

    def test_exemplos(self):
        self.assertIn("inq-antecipado", ids(EXEMPLOS["aluguel"], c=True))
        self.assertNotIn("cdc-multa", ids(EXEMPLOS["aluguel"], c=True))
        self.assertEqual(ids(EXEMPLOS["adequado"], c=True), set())

    def test_locacao_regular(self):
        for t in ["A locatária pagará caução de 3 (três) meses de aluguel, sem fiador.",
                  "O locatário pagará multa de 3 aluguéis, proporcional ao tempo restante do contrato.",
                  "As despesas extraordinárias de condomínio serão pagas pelo locador, e o locatário pagará as ordinárias.",
                  "O locador não poderá entrar no imóvel sem aviso ao locatário.",
                  "O aluguel de R$ 1.500,00 será reajustado anualmente pelo IPCA.",
                  "A garantia da locação será seguro-fiança contratado pelo locatário.",
                  "O locatário pagará multa de 10% por atraso no aluguel."]:
            self.assertEqual(ids(t), set(), t)

    def test_consumo_regular(self):
        for t in ["A contratada não se exime de responsabilidade perante o consumidor.",
                  "O preço não poderá ser reajustado unilateralmente pela contratada ao cliente.",
                  "Os dados pessoais do cliente não serão compartilhados com terceiros.",
                  "Em caso de atraso, o cliente pagará multa de 2%.",
                  "A arbitragem é facultativa ao consumidor."]:
            self.assertEqual(ids(t), set(), t)

    def test_consumo_abusivo(self):
        for t, r in [("A loja não efetuará troca, produto sem garantia ao cliente.", "cdc-garantia"),
                     ("O comprador perderá a totalidade das parcelas pagas.", "cdc-parcelas"),
                     ("A contratação do empréstimo fica condicionada à contratação de seguro do banco.", "cdc-casada"),
                     ("A empresa poderá cancelar o plano a qualquer momento sem aviso ao cliente.", "cdc-cancelar"),
                     ("A loja não se responsabiliza por vazamento de dados do cliente.", "lgpd-vazamento")]:
            self.assertIn(r, ids(t), t)


class Nucleo(unittest.TestCase):
    def test_pix(self):
        self.assertEqual(pix.crc16("123456789"), "29B1")
        self.assertIn("5406100.00", A.PIX["codigo"])

    def test_swap_e_grover(self):
        import numpy as np
        a = np.eye(4)[0]
        f, p0 = quantico.teste_swap(a, np.array([a, np.eye(4)[1]]))
        self.assertAlmostEqual(p0[0], 1); self.assertAlmostEqual(p0[1], .5); self.assertLess(f[1], .05)
        self.assertAlmostEqual(quantico.grover([2], 4)["depois"], 1)
        for n in range(1, 60):
            for m in {1, (n + 1) // 2, n}:
                self.assertGreater(quantico.grover(range(m), n)["depois"], .8)

    def test_extrator(self):
        h = ("<p>Art. 1º Texto <strike>velho</strike> novo.</p><p>I - um;</p><p><strike>Art. 2º Revogado</strike></p>"
             "<p>Art. 42-A. Letra.</p><p>“Art. 3º citado</p><p>Art. 5º-A X</p><h3>CAPÍTULO II</h3><p>Art. 6&deg; Fim</p>").replace("42-A", "2-A")
        r = extrair(h)
        self.assertEqual(list(r), ["1", "2-A", "5-A", "6"]); self.assertNotIn("velho", r["1"]); self.assertIn("I - um", r["1"])


class Web(unittest.TestCase):
    def setUp(self):
        self.c = A.app.test_client()

    def test_paginas(self):
        self.assertEqual(self.c.get("/").status_code, 200)
        for m in ("classica", "quantica"):
            self.assertEqual(self.c.post("/api/consultar", json={"texto": "caução de 5 aluguéis", "modo": m}).json["analise"]["veredito"], "desacordo")
            self.assertEqual(self.c.post("/api/analisar", data={"texto": EXEMPLOS["servico"], "modo": m}).status_code, 200)

    def test_erros(self):
        self.assertEqual(self.c.post("/api/consultar", data="x").status_code, 400)
        self.assertEqual(self.c.post("/api/analisar", data={"pdf": (io.BytesIO(b"abc"), "a.pdf")}).status_code, 400)
        self.assertEqual(self.c.post("/api/analisar", data={"pdf": (io.BytesIO(b"%PDF-1.4 lixo"), "a.pdf")}).status_code, 400)
        self.assertEqual(self.c.post("/api/analisar", data={"pdf": (io.BytesIO(b"0" * 11_000_000), "a.pdf")}).status_code, 413)


if __name__ == "__main__":
    unittest.main()
