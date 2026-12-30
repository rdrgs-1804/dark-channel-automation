"""Revisão automática das imagens."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageStat


def _quase_igual(a: Path, b: Path) -> bool:
    with Image.open(a) as ia, Image.open(b) as ib:
        ia = ia.convert("RGB").resize((64, 36))
        ib = ib.convert("RGB").resize((64, 36))
        diff = 0
        pa = list(ia.get_flattened_data()) if hasattr(ia, "get_flattened_data") else list(ia.getdata())
        pb = list(ib.get_flattened_data()) if hasattr(ib, "get_flattened_data") else list(ib.getdata())
        for ca, cb in zip(pa, pb):
            diff += sum(abs(x - y) for x, y in zip(ca, cb))
        return diff / (len(pa) * 3) < 4


def revisar_cena(caminho: Path, anterior: Path | None, largura_min: int = 640) -> list[str]:
    problemas = []
    if not caminho.exists() or caminho.stat().st_size == 0:
        return ["arquivo ausente"]
    with Image.open(caminho) as imagem:
        largura, altura = imagem.size
        if largura < largura_min:
            problemas.append("largura abaixo de 640")
        if abs((largura / altura) - (16 / 9)) > 0.08:
            problemas.append("proporção fora de 16:9")
        cinza = imagem.convert("L")
        if ImageStat.Stat(cinza).var[0] < 8:
            problemas.append("imagem quase vazia")
    if anterior and anterior.exists() and _quase_igual(caminho, anterior):
        problemas.append("cena repetida")
    return problemas


def revisar_pasta(pasta: Path, cenas: list[Path]) -> dict:
    resultado = {"cenas": [], "ok": True}
    anterior = None
    for cena in cenas:
        problemas = revisar_cena(cena, anterior)
        resultado["cenas"].append({"arquivo": cena.name, "problemas": problemas})
        if problemas:
            resultado["ok"] = False
        else:
            anterior = cena
    (pasta / "revisao-cenas.json").write_text(
        json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return resultado
