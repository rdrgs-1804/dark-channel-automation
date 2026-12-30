"""Estado do vídeo e retomada."""

from __future__ import annotations

import sqlite3
from pathlib import Path

from fabrica import db

PROXIMO = {
    "rascunho": "roteiro",
    "falhou": None,
    "roteiro_pronto": "aprovacao_roteiro",
    "roteiro_aprovado": "voz",
    "voz_pronta": "imagem",
    "cenas_prontas": "revisao",
    "revisao_ok": "montagem",
    "montado": "pacote",
    "pacote_pronto": "aprovacao_video",
    "video_aprovado": None,
}


def arquivo_integro(caminho: Path) -> bool:
    return caminho.exists() and caminho.stat().st_size > 0


def etapa_atual(conn: sqlite3.Connection, video_id: str) -> str:
    video = db.obter_video(conn, video_id)
    if video is None:
        raise KeyError(video_id)
    if video["estado"] == "falhou":
        return video["etapa_falha"] or "roteiro"
    return PROXIMO.get(video["estado"]) or video["estado"]


def falhar(conn: sqlite3.Connection, video_id: str, etapa: str, motivo: str) -> None:
    db.mudar_estado(conn, video_id, "falhou", etapa_falha=etapa, motivo=motivo)
    db.registrar_evento(conn, motivo, video_id=video_id, etapa=etapa)
