"""Gera o Pix Copia e Cola (BR Code estático) e o QR Code em SVG."""
import io
import unicodedata

import segno


def _campo(i, v):
    return f"{i}{len(v):02d}{v}"


def crc16(s):
    crc = 0xFFFF
    for b in s.encode("ascii"):
        crc ^= b << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021 if crc & 0x8000 else crc << 1) & 0xFFFF
    return f"{crc:04X}"


def _ascii(s, n):
    return unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().upper()[:n].strip()


def payload(chave, valor, nome, cidade, txid="***"):
    p = (_campo("00", "01") + _campo("26", _campo("00", "br.gov.bcb.pix") + _campo("01", chave)) + _campo("52", "0000")
         + _campo("53", "986") + _campo("54", f"{valor:.2f}") + _campo("58", "BR") + _campo("59", _ascii(nome, 25))
         + _campo("60", _ascii(cidade, 15)) + _campo("62", _campo("05", txid)) + "6304")
    return p + crc16(p)


def qr_svg(texto):
    b = io.BytesIO()
    segno.make(texto, error="m", micro=False).save(b, kind="svg", border=4, dark="#000", light="#fff",
                                                  xmldecl=False, omitsize=True, title="QR Code Pix")
    return b.getvalue().decode()
