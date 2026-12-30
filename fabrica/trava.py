"""Trava de repetição do capítulo 10."""

from __future__ import annotations

import re
import unicodedata


def normalizar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto or "")
    sem_acento = "".join(ch for ch in sem_acento if not unicodedata.combining(ch))
    limpo = re.sub(r"[^a-z0-9\s]", " ", sem_acento.lower())
    return re.sub(r"\s+", " ", limpo).strip()


def trigramas(texto: str) -> set[str]:
    palavras = normalizar(texto).split()
    if len(palavras) < 3:
        return {" ".join(palavras)} if palavras else set()
    return {" ".join(palavras[i : i + 3]) for i in range(len(palavras) - 2)}


def similaridade(a: str, b: str) -> float:
    ta, tb = trigramas(a), trigramas(b)
    if not ta or not tb:
        return 1.0 if normalizar(a) == normalizar(b) and normalizar(a) else 0.0
    return len(ta & tb) / len(ta | tb)


def _trio(ficha: dict) -> tuple[str, str, str]:
    return (
        normalizar(ficha.get("lugar", "")),
        normalizar(ficha.get("ameaca", "")),
        normalizar(ficha.get("desfecho", "")),
    )


def _frases_longas(texto: str, tamanho: int = 12) -> set[str]:
    palavras = normalizar(texto).split()
    if len(palavras) < tamanho:
        return set()
    return {" ".join(palavras[i : i + tamanho]) for i in range(len(palavras) - tamanho + 1)}


def copia_referencia(roteiro: str, referencias: list[str]) -> bool:
    novas = _frases_longas(roteiro)
    if not novas:
        return False
    for referencia in referencias:
        if novas & _frases_longas(referencia):
            return True
    return False


def avaliar(nova: dict, anteriores: list[dict], limiares: dict, referencias: list[str] | None = None) -> list[str]:
    motivos: list[str] = []
    if copia_referencia(nova.get("roteiro", ""), referencias or []):
        motivos.append("copia")
    if not anteriores:
        return motivos
    ultimo = anteriores[-1]
    if normalizar(nova.get("estrutura", "")) == normalizar(ultimo.get("estrutura", "")):
        motivos.append("estrutura seguida")
    recentes = anteriores[-5:]
    mesma = sum(
        1
        for item in recentes
        if normalizar(item.get("estrutura", "")) == normalizar(nova.get("estrutura", ""))
    )
    if mesma >= 2:
        motivos.append("estrutura recente")
    if len(anteriores) >= 2:
        d1 = normalizar(anteriores[-1].get("desfecho", ""))
        d2 = normalizar(anteriores[-2].get("desfecho", ""))
        if d1 and d1 == d2 == normalizar(nova.get("desfecho", "")):
            motivos.append("desfecho seguido")
    trio = _trio(nova)
    for antigo in anteriores:
        if trio == _trio(antigo) and all(trio):
            motivos.append("trio")
            break
        if similaridade(nova.get("gancho", ""), antigo.get("gancho", "")) > float(limiares["gancho"]):
            motivos.append("gancho")
            break
        if similaridade(nova.get("roteiro", ""), antigo.get("roteiro", "")) > float(limiares["roteiro"]):
            motivos.append("roteiro")
            break
        titulo_novo = normalizar(nova.get("titulo", ""))
        titulo_antigo = normalizar(antigo.get("titulo", ""))
        if titulo_novo and (
            titulo_novo == titulo_antigo
            or similaridade(nova.get("titulo", ""), antigo.get("titulo", "")) > float(limiares["titulo"])
        ):
            motivos.append("titulo")
            break
    # unique preserve order
    vistos = []
    for motivo in motivos:
        if motivo not in vistos:
            vistos.append(motivo)
    return vistos
