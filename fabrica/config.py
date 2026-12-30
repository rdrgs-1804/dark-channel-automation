"""Caminhos, modo e trava contra IA externa."""

from __future__ import annotations

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def trabalho_atual() -> Path:
    return Path(os.environ.get("FABRICA_TRABALHO", ROOT / "trabalho"))


TRABALHO = trabalho_atual()

PASTAS = (
    "biblia",
    "licencas",
    "modelos",
    "fila",
    "producao",
    "canal",
    "registros",
)

CHAVES_IA_EXTERNA = (
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
    "GEMINI_API_KEY",
    "GOOGLE_API_KEY",
    "GROQ_API_KEY",
    "TOGETHER_API_KEY",
    "REPLICATE_API_TOKEN",
    "HF_TOKEN",
    "HUGGINGFACE_API_KEY",
    "ELEVENLABS_API_KEY",
    "STABILITY_API_KEY",
)

HOSTS_LOCAIS = ("127.0.0.1", "localhost", "::1")


class ConfiguracaoRecusada(RuntimeError):
    """A configuração tentou usar IA fora desta máquina."""


def garantir_pastas(base: Path | None = None) -> Path:
    raiz = base or TRABALHO
    for nome in PASTAS:
        (raiz / nome).mkdir(parents=True, exist_ok=True)
    return raiz


def _host_local(url: str) -> bool:
    texto = url.strip().lower()
    if not texto:
        return True
    sem_esquema = texto.split("://", 1)[-1]
    host = sem_esquema.split("/", 1)[0].split(":", 1)[0]
    return host in HOSTS_LOCAIS


def recusar_ia_externa(ambiente: dict[str, str] | None = None, config: dict | None = None) -> None:
    env = ambiente if ambiente is not None else os.environ
    encontradas = [chave for chave in CHAVES_IA_EXTERNA if env.get(chave)]
    if encontradas:
        raise ConfiguracaoRecusada(
            "IA externa recusada. Remova estas chaves do ambiente: " + ", ".join(encontradas)
        )
    dados = config or {}
    for campo in ("ollama_url", "comfyui_url"):
        url = str(dados.get(campo, ""))
        if url and not _host_local(url):
            raise ConfiguracaoRecusada(f"{campo} precisa apontar para esta máquina, não para {url}")


def carregar_config(base: Path | None = None) -> dict:
    raiz = garantir_pastas(base)
    caminho = raiz / "config.json"
    dados = {
        "modo": "ensaio",
        "ollama_url": "http://127.0.0.1:11434",
        "ollama_modelo": "qwen3",
        "comfyui_url": "http://127.0.0.1:8188",
        "voz_motor": "kokoro",
        "imagem_modelo": "z-image-turbo",
        "workflow": "",
        "fonte": "",
    }
    if caminho.exists():
        dados.update(json.loads(caminho.read_text(encoding="utf-8")))
    recusar_ia_externa(config=dados)
    if dados.get("modo") != "ensaio":
        raise ConfiguracaoRecusada("A primeira versão só opera em modo ensaio.")
    if not dados.get("workflow"):
        dados["workflow"] = str(raiz / "comfy-workflow.json")
    return dados


def pasta_video(video_id: str, base: Path | None = None) -> Path:
    pasta = (base or TRABALHO) / "producao" / video_id
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "cenas").mkdir(exist_ok=True)
    (pasta / "blocos").mkdir(exist_ok=True)
    return pasta
