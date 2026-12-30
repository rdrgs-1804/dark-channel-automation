"""Título, descrição, capítulos e thumbnail."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def _fonte(tamanho: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidatos = [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
    ]
    for caminho in candidatos:
        if Path(caminho).exists():
            return ImageFont.truetype(caminho, tamanho)
    return ImageFont.load_default()


def capitulos(blocos: list[str], duracoes: list[float]) -> str:
    linhas = []
    cursor = 0.0
    for indice, dur in enumerate(duracoes):
        marca = int(cursor)
        linhas.append(f"{marca // 60}:{marca % 60:02d} Bloco {indice + 1}")
        cursor += dur
    return "\n".join(linhas)


def montar_thumb(cena: Path, texto: str, destino: Path) -> None:
    with Image.open(cena) as base:
        imagem = base.convert("RGB").resize((1920, 1080))
    desenho = ImageDraw.Draw(imagem)
    fonte = _fonte(72)
    desenho.rectangle((40, 860, 1880, 1040), fill=(0, 0, 0))
    desenho.text((60, 900), texto[:42], font=fonte, fill=(255, 255, 255))
    imagem.save(destino, quality=90)


def gerar(pasta: Path, ficha: dict, blocos: list[str], duracoes: list[float], cena: Path) -> dict:
    titulo = ficha["titulo"][:100]
    descricao = "\n".join(
        [
            ficha["gancho"],
            "",
            capitulos(blocos, duracoes),
            "",
            "Você seguiria todas as regras?",
            "",
            "Todas as histórias deste canal são ficção.",
            "Este vídeo usa animação.",
        ]
    )
    thumb = pasta / "thumb.jpg"
    montar_thumb(cena, titulo, thumb)
    meta = {
        "titulo": titulo,
        "descricao": descricao,
        "tags": [ficha["lugar"], "terror animado", "regras"],
        "publico_infantil": False,
        "privacidade": "private",
    }
    (pasta / "descricao.txt").write_text(descricao, encoding="utf-8")
    caminho = pasta / "metadados.json"
    anterior = json.loads(caminho.read_text(encoding="utf-8")) if caminho.exists() else {}
    anterior.update(meta)
    caminho.write_text(json.dumps(anterior, ensure_ascii=False, indent=2), encoding="utf-8")
    return anterior
