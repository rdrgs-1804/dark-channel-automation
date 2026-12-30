"""Pauta e roteiro pelo Ollama local."""

from __future__ import annotations

import json
import re
import unicodedata
import urllib.error
import urllib.request

CAMPOS = ("estrutura", "lugar", "personagens", "ameaca", "desfecho", "gancho", "titulo")
TIMEOUT_OLLAMA = 600


class MotorLocalAusente(RuntimeError):
    """O modelo local não respondeu."""


def _post_local(url: str, payload: dict, timeout: int = TIMEOUT_OLLAMA) -> dict:
    pedido = urllib.request.Request(
        url.rstrip("/") + "/api/generate",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(pedido, timeout=timeout) as resposta:
            return json.loads(resposta.read().decode())
    except TimeoutError as exc:
        raise MotorLocalAusente(f"Ollama local demorou mais de {timeout}s em {url}") from exc
    except urllib.error.URLError as exc:
        raise MotorLocalAusente(f"Ollama local não respondeu em {url}") from exc


def gerar_texto(config: dict, prompt: str) -> str:
    dados = _post_local(
        config["ollama_url"],
        {"model": config["ollama_modelo"], "prompt": prompt, "stream": False},
    )
    return str(dados.get("response", "")).strip()


def _sem_acento(texto: str) -> str:
    decomposto = unicodedata.normalize("NFKD", texto)
    return "".join(ch for ch in decomposto if not unicodedata.combining(ch))


def _limpar_marca(texto: str) -> str:
    limpo = texto.strip()
    limpo = re.sub(r"^[#>\-\s]+", "", limpo)
    limpo = limpo.replace("**", "").replace("__", "").replace("`", "")
    return limpo.strip().strip("*").strip()


def ler_ficha(texto: str) -> dict:
    ficha = {campo: "" for campo in CAMPOS}
    corpo = re.sub(r"<think>.*?</think>", "", texto, flags=re.S | re.I)
    for linha in corpo.splitlines():
        limpa = _limpar_marca(linha)
        if ":" not in limpa:
            continue
        chave, valor = limpa.split(":", 1)
        chave = _sem_acento(chave).strip().lower()
        valor = _limpar_marca(valor).strip("\"'")
        if chave in ficha and not ficha[chave] and valor:
            ficha[chave] = valor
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


def texto_narrado(parte: str) -> str:
    linhas = []
    for linha in parte.splitlines():
        limpa = linha.strip().strip("*").strip()
        if not limpa or limpa == "---":
            continue
        if re.fullmatch(r"texto\s*/\s*think", limpa, flags=re.I):
            continue
        if limpa.lower().startswith("fim do roteiro"):
            break
        limpa = limpa.replace("**", "").strip()
        if limpa:
            linhas.append(limpa)
    return " ".join(linhas).strip()


def blocos(texto: str) -> list[str]:
    partes = re.split(r"\[BLOCO\s+\d+\]", texto)
    limpos = [texto_narrado(parte) for parte in partes[1:]]
    limpos = [parte for parte in limpos if parte]
    if limpos:
        return limpos
    corpo = texto_narrado(texto.split("\n\n", 1)[-1])
    return [corpo] if corpo else []
