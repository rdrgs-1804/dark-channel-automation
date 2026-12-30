"""Pauta e roteiro pelo Ollama local."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.request

CAMPOS = ("estrutura", "lugar", "personagens", "ameaca", "desfecho", "gancho", "titulo")


class MotorLocalAusente(RuntimeError):
    """O modelo local não respondeu."""


def _post_local(url: str, payload: dict, timeout: int = 180) -> dict:
    pedido = urllib.request.Request(
        url.rstrip("/") + "/api/generate",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(pedido, timeout=timeout) as resposta:
            return json.loads(resposta.read().decode())
    except urllib.error.URLError as exc:
        raise MotorLocalAusente(f"Ollama local não respondeu em {url}") from exc


def gerar_texto(config: dict, prompt: str) -> str:
    dados = _post_local(
        config["ollama_url"],
        {"model": config["ollama_modelo"], "prompt": prompt, "stream": False},
    )
    return str(dados.get("response", "")).strip()


def ler_ficha(texto: str) -> dict:
    ficha = {campo: "" for campo in CAMPOS}
    for linha in texto.splitlines():
        if ":" not in linha:
            continue
        chave, valor = linha.split(":", 1)
        chave = chave.strip().lower()
        if chave in ficha and not ficha[chave]:
            ficha[chave] = valor.strip()
    faltando = [campo for campo in CAMPOS if not ficha[campo]]
    if faltando:
        raise ValueError("roteiro sem ficha: " + ", ".join(faltando))
    ficha["roteiro"] = texto
    return ficha


def palavras(texto: str) -> int:
    return len(re.findall(r"\w+", texto, flags=re.UNICODE))


def prompt_roteiro(biblia: dict, estrutura: str, pauta: dict | None = None) -> str:
    universo = biblia["universo"]
    ideia = pauta or {}
    lugar = ideia.get("lugar") or "um lugar da lista"
    personagens = ideia.get("personagens") or "personagens da lista"
    return f"""
Escreva um roteiro em português do Brasil para o canal {biblia['nome']}.
Formato: regras de terror. Estrutura obrigatória: {estrutura}.
Lugar desta história: {lugar}.
Personagens desta história: {personagens}.
Lugares permitidos: {", ".join(universo['lugares'])}.
Personagens permitidos: {", ".join(universo['personagens'])}.
Regra do mundo: {universo['regra_do_mundo']}
Objeto-símbolo: {universo['objeto_simbolo']}
Duração alvo: {biblia['duracao_min']} a {biblia['duracao_max']} minutos.
A história é ficção. Não apresente como fato real.

Comece exatamente com estas linhas:
estrutura: {estrutura}
lugar: {lugar}
personagens: {personagens}
ameaca:
desfecho:
gancho:
titulo:

Depois escreva o roteiro narrado em segunda pessoa, separado em blocos marcados assim:
[BLOCO 1]
texto
""".strip()


def blocos(texto: str) -> list[str]:
    partes = re.split(r"\[BLOCO\s+\d+\]", texto)
    limpos = [parte.strip() for parte in partes[1:] if parte.strip()]
    if limpos:
        return limpos
    corpo = texto.split("\n\n", 1)[-1].strip()
    return [corpo] if corpo else []
