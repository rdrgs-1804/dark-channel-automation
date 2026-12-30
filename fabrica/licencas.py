"""Registro de licença. Sem uso comercial, o arquivo não entra."""

from __future__ import annotations

import sqlite3
from datetime import date


class LicencaRecusada(RuntimeError):
    """O arquivo não tem licença comercial registrada."""


def registrar(
    conn: sqlite3.Connection,
    *,
    nome: str,
    licenca: str,
    uso_comercial: bool,
    versao: str = "",
    origem: str = "",
    arquivo: str = "",
    conferido_em: str | None = None,
) -> None:
    conn.execute(
        """
        INSERT INTO licencas (nome, versao, origem, licenca, uso_comercial, conferido_em, arquivo)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(nome) DO UPDATE SET
            versao = excluded.versao,
            origem = excluded.origem,
            licenca = excluded.licenca,
            uso_comercial = excluded.uso_comercial,
            conferido_em = excluded.conferido_em,
            arquivo = excluded.arquivo
        """,
        (
            nome,
            versao,
            origem,
            licenca,
            1 if uso_comercial else 0,
            conferido_em or date.today().isoformat(),
            arquivo,
        ),
    )
    conn.commit()


def exigir_comercial(conn: sqlite3.Connection, nome: str) -> sqlite3.Row:
    linha = conn.execute("SELECT * FROM licencas WHERE nome = ?", (nome,)).fetchone()
    if linha is None:
        raise LicencaRecusada(f"{nome} não está no registro de licenças")
    if not linha["uso_comercial"]:
        raise LicencaRecusada(f"{nome} não permite uso comercial ({linha['licenca']})")
    return linha
