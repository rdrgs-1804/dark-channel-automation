"""As duas aprovações. Sem o arquivo, a fila não avança."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path


class AprovacaoAusente(RuntimeError):
    """A etapa seguinte pediu uma aprovação que ainda não existe."""


def _agora() -> str:
    return datetime.now(timezone.utc).isoformat()


def gravar(pasta: Path, tipo: str, marca: str) -> Path:
    if tipo not in ("roteiro", "video"):
        raise ValueError("tipo de aprovação desconhecido")
    if not marca.strip():
        raise ValueError("a aprovação precisa da sua marca")
    caminho = pasta / f"aprovacao-{tipo}.json"
    caminho.write_text(
        json.dumps({"tipo": tipo, "marca": marca.strip(), "em": _agora()}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return caminho


def exigir(pasta: Path, tipo: str) -> dict:
    caminho = pasta / f"aprovacao-{tipo}.json"
    if not caminho.exists():
        raise AprovacaoAusente(f"falta aprovacao-{tipo}.json")
    return json.loads(caminho.read_text(encoding="utf-8"))
