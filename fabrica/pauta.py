"""Escolhe a ideia do próximo vídeo dentro do universo."""

from __future__ import annotations

import json
from pathlib import Path


def escolher(biblia: dict, anteriores: list[dict]) -> dict:
    estruturas = list(biblia["estruturas"])
    lugares = list(biblia["universo"]["lugares"])
    personagens = list(biblia["universo"]["personagens"])
    ultima = anteriores[-1].get("estrutura") if anteriores else None
    estrutura = next((item for item in estruturas if item != ultima), estruturas[0])
    lugar = lugares[len(anteriores) % len(lugares)]
    elenco = personagens[len(anteriores) % len(personagens) :][:2]
    if len(elenco) < 2:
        elenco = personagens[:2]
    return {
        "estrutura": estrutura,
        "lugar": lugar,
        "personagens": ", ".join(elenco),
        "objeto": biblia["universo"]["objeto_simbolo"],
    }


def gravar(pasta: Path, pauta: dict) -> Path:
    caminho = pasta / "pauta.json"
    caminho.write_text(json.dumps(pauta, ensure_ascii=False, indent=2), encoding="utf-8")
    return caminho
