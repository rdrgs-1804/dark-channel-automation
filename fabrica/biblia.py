"""Leitura e validação da bíblia do canal."""

from __future__ import annotations

import json
from pathlib import Path

OBRIGATORIOS = (
    "formato",
    "nome",
    "idioma",
    "pais",
    "duracao_min",
    "duracao_max",
    "voz",
    "universo",
    "estruturas",
    "limiares",
)

UNIVERSOS = ("lugares", "personagens", "regra_do_mundo", "objeto_simbolo")
LIMIARES = ("gancho", "roteiro", "titulo")


class BibliaInvalida(ValueError):
    """A bíblia não tem os campos que a fábrica precisa."""


def carregar(caminho: Path) -> dict:
    if not caminho.exists():
        raise BibliaInvalida(f"bíblia ausente: {caminho}")
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    faltando = [campo for campo in OBRIGATORIOS if campo not in dados]
    if faltando:
        raise BibliaInvalida("bíblia incompleta: " + ", ".join(faltando))
    if dados["formato"] not in ("regras", "palito"):
        raise BibliaInvalida("formato precisa ser regras ou palito")
    universo = dados["universo"]
    falta_universo = [campo for campo in UNIVERSOS if campo not in universo]
    if falta_universo:
        raise BibliaInvalida("universo incompleto: " + ", ".join(falta_universo))
    if len(universo["lugares"]) < 4 or len(universo["personagens"]) < 4:
        raise BibliaInvalida("o universo precisa de pelo menos 4 lugares e 4 personagens")
    if len(dados["estruturas"]) < 2:
        raise BibliaInvalida("a bíblia precisa de mais de uma estrutura")
    falta_limiar = [campo for campo in LIMIARES if campo not in dados["limiares"]]
    if falta_limiar:
        raise BibliaInvalida("limiares incompletos: " + ", ".join(falta_limiar))
    return dados
