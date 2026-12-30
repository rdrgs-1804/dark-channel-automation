"""Narração local, bloco por bloco."""

from __future__ import annotations

import wave
from pathlib import Path


class VozIndisponivel(RuntimeError):
    """O motor de voz local não está instalado."""


def _kokoro(texto: str, destino: Path, voz: str) -> None:
    try:
        from fabrica.dependencias import _preparar_espeak

        _preparar_espeak()
        import numpy as np
        import soundfile as sf
        from kokoro import KPipeline
    except ImportError as exc:
        raise VozIndisponivel(
            "Kokoro não está instalado. Instale o motor local antes de gerar a narração."
        ) from exc
    pipeline = KPipeline(lang_code="p")
    partes = []
    for _, _, audio in pipeline(texto, voice=voz):
        partes.append(audio)
    if not partes:
        raise VozIndisponivel("Kokoro não devolveu áudio")
    onda = np.concatenate(partes)
    sf.write(destino, onda, 24000)


def sintetizar_bloco(texto: str, destino: Path, voz: str, motor: str = "kokoro") -> None:
    destino.parent.mkdir(parents=True, exist_ok=True)
    if motor != "kokoro":
        raise VozIndisponivel(f"motor de voz não suportado nesta versão: {motor}")
    _kokoro(texto, destino, voz)


def juntar(blocos: list[Path], destino: Path) -> None:
    if not blocos:
        raise ValueError("não há blocos para juntar")
    with wave.open(str(blocos[0]), "rb") as primeiro:
        params = primeiro.getparams()
        quadros = [primeiro.readframes(primeiro.getnframes())]
    for caminho in blocos[1:]:
        with wave.open(str(caminho), "rb") as atual:
            if atual.getparams()[:3] != params[:3]:
                raise ValueError(f"bloco com formato diferente: {caminho}")
            quadros.append(atual.readframes(atual.getnframes()))
    with wave.open(str(destino), "wb") as saida:
        saida.setparams(params)
        for quadro in quadros:
            saida.writeframes(quadro)


def narrar(pasta: Path, textos: list[str], voz: str, motor: str, sintetizar=sintetizar_bloco) -> Path:
    caminhos = []
    for indice, texto in enumerate(textos, start=1):
        destino = pasta / "blocos" / f"{indice:02d}.wav"
        if not destino.exists() or destino.stat().st_size == 0:
            sintetizar(texto, destino, voz, motor)
        caminhos.append(destino)
    final = pasta / "narracao.wav"
    juntar(caminhos, final)
    return final
