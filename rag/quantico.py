"""Simulação de circuitos quânticos por vetor de estado, só com NumPy.

É uma SIMULAÇÃO em computador clássico: não usa hardware quântico e não traz ganho de velocidade.
"""
import math

import numpy as np

QUBITS_DADOS = 6      # 2^6 = 64 amplitudes por artigo
MEDICOES = 8192


def teste_swap(a, B, medicoes=MEDICOES, semente=42):
    """Teste SWAP entre |a> e cada |b>. Devolve a fidelidade estimada |<a|b>|² e P(0)."""
    B = np.atleast_2d(B)
    ab = np.einsum("i,nj->nij", a, B)           # registradores |a>|b>
    ba = ab.transpose(0, 2, 1)                  # efeito do CSWAP quando o auxiliar é |1>
    p0 = np.clip((np.abs((ab + ba) / 2) ** 2).sum(axis=(1, 2)), 0, 1)   # após o 2º Hadamard, auxiliar em |0>
    est = np.random.default_rng(semente).binomial(medicoes, p0) / medicoes
    return np.clip(2 * est - 1, 0, 1), p0


def grover(marcados, itens):
    """Busca de Grover: amplifica a probabilidade de medir os índices marcados."""
    marcados = sorted(set(marcados))
    m = len(marcados)
    if not m:
        return None
    q = max(2, math.ceil(math.log2(max(itens, 2))))
    while 2 ** q < 4 * m:                        # um qubit extra evita marcar mais de 1/4 dos estados
        q += 1
    n = 2 ** q
    est = np.full(n, 1 / math.sqrt(n))
    ang = math.asin(math.sqrt(m / n))
    it = max(1, round(math.pi / (4 * ang) - 0.5))
    curva = [m / n]
    for _ in range(it):
        est[marcados] *= -1                      # oráculo
        est = 2 * est.mean() - est               # difusor
        curva.append(float((est[marcados] ** 2).sum()))
    return {"qubits": q, "estados": n, "marcados": m, "iteracoes": it, "antes": m / n, "depois": curva[-1],
            "curva": [round(c, 4) for c in curva]}
