"""Cenas pelo ComfyUI local."""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from fabrica.roteiro import MotorLocalAusente


def _abrir(url: str, data: bytes | None = None, timeout: int = 30) -> bytes:
    pedido = urllib.request.Request(url, data=data, method="POST" if data else "GET")
    if data:
        pedido.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(pedido, timeout=timeout) as resposta:
            return resposta.read()
    except urllib.error.URLError as exc:
        raise MotorLocalAusente(f"ComfyUI local não respondeu em {url}") from exc


def comfy_disponivel(base: str) -> bool:
    try:
        _abrir(base.rstrip("/") + "/system_stats")
        return True
    except MotorLocalAusente:
        return False


def prompt_cena(biblia: dict, lugar: str, personagens: str, bloco: str) -> str:
    visual = biblia.get("visual", {})
    return (
        f"Ilustração de terror, traço {visual.get('traco', 'sombrio')}, "
        f"paleta {visual.get('paleta', 'escura')}, lugar {lugar}, "
        f"personagens {personagens}. Cena: {bloco[:240]}. "
        "Sem texto escrito na imagem."
    )


def gerar_cena(config: dict, biblia: dict, destino: Path, lugar: str, personagens: str, bloco: str) -> None:
    if destino.exists() and destino.stat().st_size > 0:
        return
    workflow_path = Path(config.get("workflow", ""))
    if not workflow_path.exists():
        raise MotorLocalAusente(
            "ComfyUI precisa de trabalho/comfy-workflow.json e do servidor local em execução"
        )
    base = config["comfyui_url"].rstrip("/")
    if not comfy_disponivel(base):
        raise MotorLocalAusente("ComfyUI local não está em execução")
    workflow = json.loads(workflow_path.read_text(encoding="utf-8"))
    texto = prompt_cena(biblia, lugar, personagens, bloco)
    aplicado = False
    for no in workflow.values():
        if isinstance(no, dict) and no.get("_meta", {}).get("title") == "FABRICA_PROMPT":
            no.setdefault("inputs", {})["text"] = texto
            aplicado = True
    if not aplicado:
        raise MotorLocalAusente("o workflow não tem o nó FABRICA_PROMPT")
    enviado = json.loads(_abrir(base + "/prompt", json.dumps({"prompt": workflow}).encode()))
    prompt_id = enviado.get("prompt_id")
    if not prompt_id:
        raise MotorLocalAusente("ComfyUI não devolveu prompt_id")
    imagem = None
    for _ in range(600):
        historico = json.loads(_abrir(base + "/history/" + prompt_id))
        item = historico.get(prompt_id)
        if item and item.get("status", {}).get("status_str") == "error":
            raise MotorLocalAusente("ComfyUI falhou ao desenhar a cena")
        if item and item.get("outputs"):
            for saida in item["outputs"].values():
                for arquivo in saida.get("images", []):
                    consulta = urllib.parse.urlencode(
                        {
                            "filename": arquivo["filename"],
                            "subfolder": arquivo.get("subfolder", ""),
                            "type": arquivo.get("type", "output"),
                        }
                    )
                    imagem = _abrir(base + "/view?" + consulta, timeout=60)
                    break
                if imagem:
                    break
        if imagem:
            break
        time.sleep(1)
    if not imagem:
        raise MotorLocalAusente("ComfyUI não devolveu a imagem da cena")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(imagem)
