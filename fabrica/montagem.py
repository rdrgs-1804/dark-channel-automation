"""Montagem local com FFmpeg, legenda e loudness."""

from __future__ import annotations

import json
import re
import subprocess
import wave
from pathlib import Path


class MontagemFalhou(RuntimeError):
    """O vídeo não passou na conferência de montagem."""


def duracao_wav(caminho: Path) -> float:
    with wave.open(str(caminho), "rb") as audio:
        return audio.getnframes() / float(audio.getframerate())


def escrever_legendas(pasta: Path, blocos: list[str], wavs: list[Path]) -> Path:
    linhas = []
    cursor = 0.0
    for indice, (texto, wav) in enumerate(zip(blocos, wavs), start=1):
        dur = duracao_wav(wav)
        linhas.append(str(indice))
        linhas.append(f"{_ts(cursor)} --> {_ts(cursor + dur)}")
        linhas.append(texto.replace("\n", " "))
        linhas.append("")
        cursor += dur
    destino = pasta / "legendas.srt"
    destino.write_text("\n".join(linhas), encoding="utf-8")
    return destino


def _ts(segundos: float) -> str:
    ms = int(round(segundos * 1000))
    h, resto = divmod(ms, 3_600_000)
    m, resto = divmod(resto, 60_000)
    s, milli = divmod(resto, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{milli:03d}"


def _rodar(cmd: list[str]) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(cmd, check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as exc:
        detalhe = (exc.stderr or exc.stdout or str(exc)).strip()
        raise MontagemFalhou(detalhe[-800:] or "o FFmpeg parou na montagem") from exc


def caminho_no_filtro(texto: str) -> str:
    return texto.replace("\\", "/").replace(":", r"\:").replace("'", r"\'")


def filtro_legendas(caminho: Path) -> str:
    return f"subtitles='{caminho_no_filtro(caminho.resolve().as_posix())}'"


def _medir_loudnorm(caminho: Path) -> dict:
    proc = subprocess.run(
        [
            "ffmpeg",
            "-i",
            str(caminho),
            "-af",
            "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
    )
    texto = proc.stderr
    inicio = texto.rfind("{")
    fim = texto.rfind("}")
    if inicio < 0 or fim < inicio:
        raise MontagemFalhou("não foi possível medir o volume antes da montagem")
    return json.loads(texto[inicio : fim + 1])


def medir_loudness(caminho: Path) -> dict:
    proc = subprocess.run(
        [
            "ffmpeg",
            "-i",
            str(caminho),
            "-af",
            "ebur128=peak=true",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
    )
    texto = proc.stderr
    integrado = re.findall(r"I:\s+(-?\d+(?:\.\d+)?) LUFS", texto)
    pico = re.findall(r"Peak:\s+(-?\d+(?:\.\d+)?) dBFS", texto)
    if not integrado:
        raise MontagemFalhou("não foi possível medir a loudness")
    return {
        "lufs": float(integrado[-1]),
        "pico": float(pico[-1]) if pico else None,
    }


def montar(pasta: Path, cenas: list[Path], narracao: Path, legendas: Path) -> Path:
    if not cenas:
        raise MontagemFalhou("não há cenas para montar")
    lista = pasta / "cenas.txt"
    dur = duracao_wav(narracao) / len(cenas)
    linhas = []
    for cena in cenas:
        linhas.append(f"file '{cena.resolve().as_posix()}'")
        linhas.append(f"duration {dur:.3f}")
    linhas.append(f"file '{cenas[-1].resolve().as_posix()}'")
    lista.write_text("\n".join(linhas), encoding="utf-8")
    bruto = pasta / "video-bruto.mp4"
    _rodar(
        [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(lista),
            "-i",
            str(narracao),
            "-vf",
            "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-ar",
            "48000",
            "-shortest",
            str(bruto),
        ]
    )
    final = pasta / "video.mp4"
    medida_entrada = _medir_loudnorm(bruto)
    filtro_volume = (
        "loudnorm=I=-14:TP=-1.5:LRA=11:"
        f"measured_I={medida_entrada['input_i']}:"
        f"measured_TP={medida_entrada['input_tp']}:"
        f"measured_LRA={medida_entrada['input_lra']}:"
        f"measured_thresh={medida_entrada['input_thresh']}:"
        f"offset={medida_entrada['target_offset']}:"
        "linear=true"
    )
    _rodar(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(bruto),
            "-vf",
            filtro_legendas(legendas),
            "-af",
            filtro_volume,
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-ar",
            "48000",
            str(final),
        ]
    )
    medida = medir_loudness(final)
    if not (-15 <= medida["lufs"] <= -13):
        ajuste = -14.0 - medida["lufs"]
        corrigido = pasta / "video-volume.mp4"
        _rodar(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(final),
                "-c:v",
                "copy",
                "-af",
                f"volume={ajuste:.2f}dB",
                "-c:a",
                "aac",
                "-ar",
                "48000",
                str(corrigido),
            ]
        )
        corrigido.replace(final)
        medida = medir_loudness(final)
    for limite in ("0.79", "0.70", "0.63"):
        if medida["pico"] is None or medida["pico"] <= -1:
            break
        limitado = pasta / "video-pico.mp4"
        _rodar(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(final),
                "-c:v",
                "copy",
                "-af",
                f"alimiter=limit={limite}:level=false",
                "-c:a",
                "aac",
                "-ar",
                "48000",
                str(limitado),
            ]
        )
        limitado.replace(final)
        medida = medir_loudness(final)
    if medida["lufs"] < -15 and (medida["pico"] is None or medida["pico"] < -1.2):
        folga = 1.0 if medida["pico"] is None else (-1.2 - medida["pico"])
        ajuste = min(-14.0 - medida["lufs"], folga)
        if ajuste > 0.05:
            corrigido = pasta / "video-volume.mp4"
            _rodar(
                [
                    "ffmpeg",
                    "-y",
                    "-i",
                    str(final),
                    "-c:v",
                    "copy",
                    "-af",
                    f"volume={ajuste:.2f}dB",
                    "-c:a",
                    "aac",
                    "-ar",
                    "48000",
                    str(corrigido),
                ]
            )
            corrigido.replace(final)
            medida = medir_loudness(final)
    if not (-15 <= medida["lufs"] <= -13):
        raise MontagemFalhou(f"loudness fora do alvo: {medida['lufs']} LUFS")
    if medida["pico"] is not None and medida["pico"] > -1:
        raise MontagemFalhou(f"pico acima de -1 dBTP: {medida['pico']}")
    meta_path = pasta / "metadados.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    meta["loudness"] = medida
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return final
