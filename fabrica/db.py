"""Registro SQLite da fábrica."""

from __future__ import annotations

import sqlite3
from pathlib import Path

ESTADOS = (
    "rascunho",
    "roteiro_pronto",
    "roteiro_aprovado",
    "voz_pronta",
    "cenas_prontas",
    "revisao_ok",
    "montado",
    "pacote_pronto",
    "video_aprovado",
    "enviando",
    "publicado",
    "falhou",
)

SCHEMA = """
CREATE TABLE IF NOT EXISTS videos (
    id TEXT PRIMARY KEY,
    estado TEXT NOT NULL,
    etapa_falha TEXT,
    motivo_falha TEXT,
    estrutura TEXT,
    lugar TEXT,
    personagens TEXT,
    ameaca TEXT,
    desfecho TEXT,
    gancho TEXT,
    titulo TEXT,
    roteiro TEXT,
    aprovado_roteiro_em TEXT,
    aprovado_video_em TEXT
);
CREATE TABLE IF NOT EXISTS publicacoes (
    video_id TEXT PRIMARY KEY,
    youtube_id TEXT,
    sessao TEXT,
    privacidade TEXT,
    horario TEXT
);
CREATE TABLE IF NOT EXISTS retencao (
    youtube_id TEXT NOT NULL,
    lido_em TEXT NOT NULL,
    pontos TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS licencas (
    nome TEXT PRIMARY KEY,
    versao TEXT,
    origem TEXT,
    licenca TEXT NOT NULL,
    uso_comercial INTEGER NOT NULL,
    conferido_em TEXT NOT NULL,
    arquivo TEXT
);
"""


def conectar(caminho: Path) -> sqlite3.Connection:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(caminho)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def criar_video(conn: sqlite3.Connection, video_id: str) -> None:
    conn.execute(
        "INSERT OR IGNORE INTO videos (id, estado) VALUES (?, 'rascunho')",
        (video_id,),
    )
    conn.commit()


def obter_video(conn: sqlite3.Connection, video_id: str) -> sqlite3.Row | None:
    return conn.execute("SELECT * FROM videos WHERE id = ?", (video_id,)).fetchone()


def mudar_estado(
    conn: sqlite3.Connection,
    video_id: str,
    estado: str,
    *,
    etapa_falha: str | None = None,
    motivo: str | None = None,
) -> None:
    if estado not in ESTADOS:
        raise ValueError(f"estado desconhecido: {estado}")
    conn.execute(
        """
        UPDATE videos
        SET estado = ?, etapa_falha = ?, motivo_falha = ?
        WHERE id = ?
        """,
        (estado, etapa_falha, motivo, video_id),
    )
    conn.commit()


def gravar_ficha(conn: sqlite3.Connection, video_id: str, ficha: dict) -> None:
    conn.execute(
        """
        UPDATE videos
        SET estrutura = ?, lugar = ?, personagens = ?, ameaca = ?,
            desfecho = ?, gancho = ?, titulo = ?, roteiro = ?
        WHERE id = ?
        """,
        (
            ficha.get("estrutura"),
            ficha.get("lugar"),
            ficha.get("personagens"),
            ficha.get("ameaca"),
            ficha.get("desfecho"),
            ficha.get("gancho"),
            ficha.get("titulo"),
            ficha.get("roteiro"),
            video_id,
        ),
    )
    conn.commit()


def videos_aprovados(conn: sqlite3.Connection) -> list[sqlite3.Row]:
    return list(
        conn.execute(
            """
            SELECT * FROM videos
            WHERE aprovado_roteiro_em IS NOT NULL
            ORDER BY aprovado_roteiro_em
            """
        )
    )
