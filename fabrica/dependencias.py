"""Baixa e liga as dependências locais da fábrica."""

from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys
import tarfile
import threading
import time
import urllib.request
import zipfile
from pathlib import Path

from fabrica import db, licencas
from fabrica.config import ROOT, garantir_pastas

BLOQUEADOS = ("flux.2 klein 9b", "flux.2 dev", "flux.1 dev", "flux1-dev", "flux2-dev")

ARQUIVOS_IMAGEM = (
    (
        "z_image_turbo_bf16.safetensors",
        "diffusion_models",
        "https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/main/split_files/diffusion_models/z_image_turbo_bf16.safetensors",
        12_309_866_400,
    ),
    (
        "qwen_3_4b.safetensors",
        "text_encoders",
        "https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors",
        8_044_982_048,
    ),
    (
        "ae.safetensors",
        "vae",
        "https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/main/split_files/vae/ae.safetensors",
        335_304_388,
    ),
)

_estado = {
    "rodando": False,
    "etapa": "",
    "mensagem": "Nada sendo baixado agora.",
    "erro": None,
    "itens": [],
}
_trava = threading.Lock()
_placa_cache: dict | None = None


def _windows() -> bool:
    return platform.system() == "Windows"


def pasta_ferramentas(trabalho: Path) -> Path:
    return trabalho / "ferramentas"


def _consultar(comando: list[str]) -> str:
    try:
        consulta = subprocess.run(comando, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    if consulta.returncode != 0:
        return ""
    return consulta.stdout


def _nomes_das_placas() -> list[str]:
    nomes: list[str] = []
    if shutil.which("nvidia-smi"):
        nomes.extend(
            linha.strip()
            for linha in _consultar(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"]).splitlines()
            if linha.strip()
        )
    if _windows():
        saida = _consultar(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "Get-CimInstance Win32_VideoController | Select-Object -ExpandProperty Name",
            ]
        )
        nomes.extend(linha.strip() for linha in saida.splitlines() if linha.strip())
    elif shutil.which("lspci"):
        for linha in _consultar(["lspci"]).splitlines():
            if "VGA" in linha or "3D" in linha or "Display" in linha:
                nomes.append(linha.strip())
    vistos = []
    for nome in nomes:
        if nome not in vistos:
            vistos.append(nome)
    return vistos


def tipo_da_placa(nome: str) -> str:
    texto = nome.lower()
    if "nvidia" in texto or "geforce" in texto or "quadro" in texto or "rtx" in texto:
        return "nvidia"
    if "intel" in texto or "arc(tm)" in texto or " arc " in f" {texto} ":
        return "intel"
    if "amd" in texto or "radeon" in texto or "advanced micro devices" in texto:
        return "amd"
    return "cpu"


def placa() -> dict:
    global _placa_cache
    if _placa_cache is not None:
        return dict(_placa_cache)
    nomes = _nomes_das_placas()
    escolhida = {"tipo": "cpu", "nome": nomes[0] if nomes else "CPU", "gpu": False}
    for tipo in ("nvidia", "intel", "amd"):
        nome = next((item for item in nomes if tipo_da_placa(item) == tipo), None)
        if nome:
            escolhida = {"tipo": tipo, "nome": nome, "gpu": True}
            break
    _placa_cache = escolhida
    return dict(escolhida)


def tem_nvidia() -> bool:
    return placa()["tipo"] == "nvidia"


def tem_gpu() -> bool:
    return bool(placa()["gpu"])


def _achar(raiz: Path, nome: str) -> Path | None:
    if not raiz.exists():
        return None
    direto = raiz / nome
    if direto.exists():
        return direto
    for caminho in raiz.rglob(nome):
        return caminho
    return None


def ffmpeg_local(trabalho: Path) -> Path | None:
    nome = "ffmpeg.exe" if _windows() else "ffmpeg"
    return _achar(pasta_ferramentas(trabalho), nome)


def ollama_local(trabalho: Path) -> Path | None:
    nome = "ollama.exe" if _windows() else "ollama"
    encontrado = _achar(pasta_ferramentas(trabalho) / "ollama", nome)
    if encontrado:
        return encontrado
    sistema = shutil.which("ollama")
    return Path(sistema) if sistema else None


def comfy_raiz(trabalho: Path) -> Path | None:
    base = pasta_ferramentas(trabalho) / "comfyui"
    if not base.exists():
        return None
    candidatos = [base]
    candidatos.extend(caminho for caminho in base.rglob("main.py"))
    for candidato in candidatos:
        raiz = candidato if candidato.is_dir() else candidato.parent
        if not (raiz / "main.py").exists():
            continue
        if _windows() and not _achar(base, "python.exe"):
            continue
        return raiz
    return None


def python_comfy(trabalho: Path) -> Path | None:
    base = pasta_ferramentas(trabalho) / "comfyui"
    embutido = _achar(base, "python.exe") if _windows() else None
    if embutido and "python_embeded" in str(embutido):
        return embutido
    venv = base / "venv" / ("Scripts/python.exe" if _windows() else "bin/python")
    if venv.exists():
        return venv
    return None


def aplicar_ambiente(trabalho: Path) -> None:
    extras = []
    ffmpeg = ffmpeg_local(trabalho)
    if ffmpeg:
        extras.append(str(ffmpeg.parent))
    ollama = ollama_local(trabalho)
    if ollama:
        extras.append(str(ollama.parent))
    if extras:
        os.environ["PATH"] = os.pathsep.join(extras + [os.environ.get("PATH", "")])
    os.environ.setdefault("OLLAMA_MODELS", str(trabalho / "modelos" / "ollama"))
    _preparar_espeak()


def _preparar_espeak() -> None:
    try:
        import espeakng_loader
    except ImportError:
        return
    os.environ.setdefault("PHONEMIZER_ESPEAK_LIBRARY", espeakng_loader.get_library_path())
    os.environ.setdefault("PHONEMIZER_ESPEAK_DATA_PATH", espeakng_loader.get_data_path())


def _responde(url: str) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=1.5) as resposta:
            return 200 <= resposta.status < 500
    except Exception:
        return False


def _kokoro() -> bool:
    try:
        import kokoro  # noqa: F401
    except ImportError:
        return False
    return True


def estado_instalacao() -> dict:
    with _trava:
        return json.loads(json.dumps(_estado))


def _marcar(**kwargs) -> None:
    with _trava:
        _estado.update(kwargs)


def catalogo(trabalho: Path) -> list[dict]:
    aplicar_ambiente(trabalho)
    comfy = comfy_raiz(trabalho)
    modelos_ok = bool(comfy) and all((comfy / "models" / pasta / nome).exists() for nome, pasta, _, _ in ARQUIVOS_IMAGEM)
    workflow = trabalho / "comfy-workflow.json"
    return [
        {"id": "ffmpeg", "nome": "FFmpeg", "ok": shutil.which("ffmpeg") is not None, "tamanho": "cerca de 100 MB", "para": "montar o vídeo"},
        {"id": "ollama", "nome": "Ollama", "ok": ollama_local(trabalho) is not None, "tamanho": "cerca de 1,8 GB", "para": "rodar o modelo de roteiro"},
        {"id": "qwen3", "nome": "Qwen3", "ok": _modelo_ollama(trabalho), "tamanho": "cerca de 5,2 GB", "para": "escrever o roteiro"},
        {"id": "kokoro", "nome": "Kokoro", "ok": _kokoro(), "tamanho": "pacote Python e voz", "para": "gravar a narração"},
        {"id": "comfyui", "nome": "ComfyUI", "ok": comfy is not None, "tamanho": "cerca de 2 GB", "para": "desenhar as cenas"},
        {"id": "z-image", "nome": "Z-Image-Turbo", "ok": modelos_ok, "tamanho": "cerca de 21 GB", "para": "pesos da imagem, licença Apache 2.0"},
        {"id": "workflow", "nome": "Workflow", "ok": workflow.exists(), "tamanho": "arquivo pequeno", "para": "ligar o texto da cena ao ComfyUI"},
    ]


def _modelo_ollama(trabalho: Path) -> bool:
    pastas = (
        trabalho / "modelos" / "ollama" / "manifests",
        Path.home() / ".ollama" / "models" / "manifests",
    )
    for pasta in pastas:
        if pasta.exists() and any("qwen3" in str(caminho) for caminho in pasta.rglob("*")):
            return True
    if not _responde("http://127.0.0.1:11434/api/tags"):
        return False
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=3) as resposta:
            dados = json.loads(resposta.read().decode())
    except Exception:
        return False
    nomes = [str(item.get("name", "")) for item in dados.get("models", [])]
    return any(nome == "qwen3" or nome.startswith("qwen3:") for nome in nomes)


def _baixar(url: str, destino: Path, rotulo: str) -> None:
    destino.parent.mkdir(parents=True, exist_ok=True)
    parcial = destino.with_suffix(destino.suffix + ".part")
    pedido = urllib.request.Request(url, headers={"User-Agent": "fabrica-dark"})
    with urllib.request.urlopen(pedido, timeout=60) as resposta, parcial.open("wb") as saida:
        total = int(resposta.headers.get("Content-Length") or 0)
        lido = 0
        while True:
            bloco = resposta.read(1024 * 1024)
            if not bloco:
                break
            saida.write(bloco)
            lido += len(bloco)
            if total:
                _marcar(mensagem=f"{rotulo}: {lido * 100 // total}%")
            else:
                _marcar(mensagem=f"{rotulo}: {lido // (1024 * 1024)} MB")
    parcial.replace(destino)


def _extrair(arquivo: Path, destino: Path) -> None:
    destino.mkdir(parents=True, exist_ok=True)
    nome = arquivo.name
    if nome.endswith(".zip"):
        with zipfile.ZipFile(arquivo) as pacote:
            pacote.extractall(destino)
        return
    if nome.endswith(".tar.xz") or nome.endswith(".tar.zst") or nome.endswith(".tgz"):
        with tarfile.open(arquivo) as pacote:
            pacote.extractall(destino)
        return
    if nome.endswith(".7z"):
        _extrair_7z(arquivo, destino)
        return
    raise RuntimeError(f"não sei extrair {arquivo.name}")


def _url_7zip_linux() -> str:
    pedido = urllib.request.Request(
        "https://api.github.com/repos/ip7z/7zip/releases/latest",
        headers={"User-Agent": "fabrica-dark", "Accept": "application/vnd.github+json"},
    )
    try:
        with urllib.request.urlopen(pedido, timeout=30) as resposta:
            dados = json.loads(resposta.read().decode())
        for asset in dados.get("assets", []):
            nome = str(asset.get("name", ""))
            if nome.endswith("-linux-x64.tar.xz"):
                return str(asset["browser_download_url"])
    except Exception:
        pass
    return "https://github.com/ip7z/7zip/releases/latest/download/7z2607-linux-x64.tar.xz"


def _extrator_7z(trabalho: Path) -> Path:
    for nome in ("7z", "7zz", "7zr", "7zr.exe", "7z.exe"):
        encontrado = shutil.which(nome)
        if encontrado:
            return Path(encontrado)
    local = pasta_ferramentas(trabalho) / "7zip"
    existente = _achar(local, "7zr.exe" if _windows() else "7zz")
    if existente:
        return existente
    if _windows():
        destino = local / "7zr.exe"
        _baixar("https://www.7-zip.org/a/7zr.exe", destino, "7-Zip")
        return destino
    arquivo = local / "7zip-linux.tar.xz"
    _baixar(_url_7zip_linux(), arquivo, "7-Zip")
    _extrair(arquivo, local)
    binario = _achar(local, "7zz")
    if not binario:
        raise RuntimeError("7-Zip baixou, mas o extrator não apareceu")
    binario.chmod(binario.stat().st_mode | 0o111)
    return binario


def _trabalho_do_destino(destino: Path) -> Path:
    if destino.parent.name == "ferramentas":
        return destino.parent.parent
    return destino.parent


def _extrair_7z(arquivo: Path, destino: Path) -> None:
    extrator = _extrator_7z(_trabalho_do_destino(destino))
    resultado = subprocess.run(
        [str(extrator), "x", str(arquivo), f"-o{destino}", "-y"],
        capture_output=True,
        text=True,
    )
    if resultado.returncode != 0:
        detalhe = (resultado.stderr or resultado.stdout or "falha ao extrair").strip()
        raise RuntimeError("não foi possível extrair o pacote: " + detalhe[:400])


def _espaco_livre(caminho: Path) -> int:
    return shutil.disk_usage(caminho).free


def _recusar_bloqueado(texto: str) -> None:
    baixo = texto.lower()
    if any(nome in baixo for nome in BLOQUEADOS):
        raise RuntimeError("modelo sem licença comercial bloqueado: " + texto)


def _pip(pacotes: list[str]) -> None:
    subprocess.run([sys.executable, "-m", "pip", "install", *pacotes], check=True)


def _instalar_ffmpeg(trabalho: Path) -> None:
    if shutil.which("ffmpeg"):
        return
    destino = pasta_ferramentas(trabalho) / "ffmpeg"
    arquivo = pasta_ferramentas(trabalho) / ("ffmpeg.zip" if _windows() else "ffmpeg.tar.xz")
    url = (
        "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
        if _windows()
        else "https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-linux64-gpl.tar.xz"
    )
    _baixar(url, arquivo, "FFmpeg")
    _extrair(arquivo, destino)
    if not ffmpeg_local(trabalho):
        raise RuntimeError("FFmpeg baixou, mas o executável não apareceu")


def _instalar_ollama(trabalho: Path) -> None:
    if ollama_local(trabalho):
        return
    destino = pasta_ferramentas(trabalho) / "ollama"
    if _windows():
        arquivo = pasta_ferramentas(trabalho) / "ollama.zip"
        url = "https://github.com/ollama/ollama/releases/latest/download/ollama-windows-amd64.zip"
    else:
        arquivo = pasta_ferramentas(trabalho) / "ollama.tar.zst"
        url = "https://github.com/ollama/ollama/releases/latest/download/ollama-linux-amd64.tar.zst"
    _baixar(url, arquivo, "Ollama")
    _extrair(arquivo, destino)
    binario = ollama_local(trabalho)
    if not binario:
        raise RuntimeError("Ollama baixou, mas o executável não apareceu")
    if not _windows():
        binario.chmod(binario.stat().st_mode | 0o111)


def iniciar_ollama(trabalho: Path) -> None:
    aplicar_ambiente(trabalho)
    if _responde("http://127.0.0.1:11434/api/tags"):
        return
    binario = ollama_local(trabalho)
    if not binario:
        raise RuntimeError("Ollama ainda não está instalado")
    ambiente = os.environ.copy()
    ambiente["OLLAMA_MODELS"] = str(trabalho / "modelos" / "ollama")
    ambiente["OLLAMA_HOST"] = "127.0.0.1:11434"
    if placa()["tipo"] in ("intel", "amd"):
        ambiente["OLLAMA_VULKAN"] = "1"
        ambiente["OLLAMA_IGPU_ENABLE"] = "1"
    subprocess.Popen(
        [str(binario), "serve"],
        cwd=str(binario.parent),
        env=ambiente,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for _ in range(30):
        if _responde("http://127.0.0.1:11434/api/tags"):
            return
        time.sleep(1)
    raise RuntimeError("Ollama não respondeu depois de iniciar")


def _puxar_qwen(trabalho: Path) -> None:
    iniciar_ollama(trabalho)
    if _modelo_ollama(trabalho):
        return
    binario = ollama_local(trabalho)
    assert binario is not None
    _marcar(mensagem="Baixando Qwen3 pelo Ollama")
    subprocess.run([str(binario), "pull", "qwen3"], check=True)


def _instalar_kokoro() -> None:
    _pip(["kokoro>=0.9.4", "soundfile", "numpy", "espeakng-loader"])
    _preparar_espeak()
    if not _kokoro():
        raise RuntimeError("Kokoro não importou depois da instalação")


def _instalar_comfy(trabalho: Path) -> None:
    if comfy_raiz(trabalho):
        return
    destino = pasta_ferramentas(trabalho) / "comfyui"
    if destino.exists() and comfy_raiz(trabalho) is None:
        shutil.rmtree(destino)
    if _windows():
        arquivo = pasta_ferramentas(trabalho) / "comfyui.7z"
        marca = pasta_ferramentas(trabalho) / "comfyui.pacote"
        pacote = {
            "nvidia": "ComfyUI_windows_portable_nvidia.7z",
            "intel": "ComfyUI_windows_portable_intel.7z",
            "amd": "ComfyUI_windows_portable_amd.7z",
            "cpu": "ComfyUI_windows_portable_nvidia.7z",
        }[placa()["tipo"]]
        mesmo_pacote = marca.exists() and marca.read_text(encoding="utf-8").strip() == pacote
        if not mesmo_pacote or not arquivo.exists() or arquivo.stat().st_size < 1_000_000:
            if arquivo.exists():
                arquivo.unlink()
            _baixar(
                "https://github.com/Comfy-Org/ComfyUI/releases/latest/download/" + pacote,
                arquivo,
                "ComfyUI",
            )
            marca.write_text(pacote, encoding="utf-8")
        _marcar(mensagem="Extraindo ComfyUI")
        _extrair(arquivo, destino)
    else:
        arquivo = pasta_ferramentas(trabalho) / "comfyui.zip"
        _baixar("https://github.com/comfyanonymous/ComfyUI/archive/refs/heads/master.zip", arquivo, "ComfyUI")
        _extrair(arquivo, destino)
        raiz = comfy_raiz(trabalho)
        if raiz is None:
            raise RuntimeError("ComfyUI baixou, mas main.py não apareceu")
        venv = destino / "venv"
        subprocess.run([sys.executable, "-m", "venv", str(venv)], check=True)
        python = venv / "bin" / "python"
        subprocess.run([str(python), "-m", "pip", "install", "-r", str(raiz / "requirements.txt")], check=True)
    if comfy_raiz(trabalho) is None:
        raise RuntimeError("ComfyUI baixou, mas main.py não apareceu")


def _instalar_pesos(trabalho: Path) -> None:
    raiz = comfy_raiz(trabalho)
    if raiz is None:
        raise RuntimeError("instale o ComfyUI antes dos pesos de imagem")
    for nome, pasta, url, _tamanho in ARQUIVOS_IMAGEM:
        _recusar_bloqueado(nome)
        destino = raiz / "models" / pasta / nome
        if destino.exists() and destino.stat().st_size > 0:
            continue
        _baixar(url, destino, nome)


def _gravar_workflow(trabalho: Path) -> None:
    origem = ROOT / "exemplos" / "comfy-workflow.json"
    destino = trabalho / "comfy-workflow.json"
    destino.write_text(origem.read_text(encoding="utf-8"), encoding="utf-8")


def iniciar_comfy(trabalho: Path) -> None:
    if _responde("http://127.0.0.1:8188/system_stats"):
        return
    raiz = comfy_raiz(trabalho)
    python = python_comfy(trabalho)
    if raiz is None or python is None:
        raise RuntimeError("ComfyUI ainda não está instalado")
    comando = [
        str(python),
        "-s",
        str(raiz / "main.py"),
        "--listen",
        "127.0.0.1",
        "--port",
        "8188",
        "--disable-auto-launch",
    ]
    if _windows():
        comando.append("--windows-standalone-build")
    usar_cpu = not tem_gpu()
    if usar_cpu:
        comando.append("--cpu")
    processo = subprocess.Popen(comando, cwd=str(raiz), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        if _responde("http://127.0.0.1:8188/system_stats"):
            return
        if processo.poll() is not None:
            break
        time.sleep(1)
    if not usar_cpu:
        processo.terminate()
        comando.append("--cpu")
        processo = subprocess.Popen(comando, cwd=str(raiz), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(60):
            if _responde("http://127.0.0.1:8188/system_stats"):
                return
            time.sleep(1)
    raise RuntimeError("ComfyUI não respondeu depois de iniciar")


def registrar_licencas(trabalho: Path) -> None:
    conn = db.conectar(trabalho / "fabrica.sqlite")
    registros = (
        ("ffmpeg", "GPL/LGPL conforme o build", "https://ffmpeg.org"),
        ("ollama", "MIT", "https://github.com/ollama/ollama"),
        ("qwen3", "Apache-2.0", "https://huggingface.co/Qwen/Qwen3-8B"),
        ("kokoro", "Apache-2.0", "https://huggingface.co/hexgrad/Kokoro-82M"),
        ("z-image-turbo", "Apache-2.0", "https://huggingface.co/Tongyi-MAI/Z-Image-Turbo"),
    )
    pasta = trabalho / "licencas"
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, licenca, origem in registros:
        arquivo = pasta / f"{nome}.txt"
        arquivo.write_text(f"{nome}\n{licenca}\n{origem}\nuso comercial: sim\n", encoding="utf-8")
        licencas.registrar(
            conn,
            nome=nome,
            licenca=licenca,
            uso_comercial=True,
            origem=origem,
            arquivo=str(arquivo),
        )


def baixar(trabalho: Path) -> None:
    trabalho = garantir_pastas(trabalho)
    if _espaco_livre(trabalho) < 45 * 1024**3:
        raise RuntimeError("faltam cerca de 45 GB livres para baixar os modelos")
    passos = (
        ("ffmpeg", "FFmpeg", lambda: _instalar_ffmpeg(trabalho)),
        ("ollama", "Ollama", lambda: _instalar_ollama(trabalho)),
        ("qwen3", "Qwen3", lambda: _puxar_qwen(trabalho)),
        ("kokoro", "Kokoro", _instalar_kokoro),
        ("comfyui", "ComfyUI", lambda: _instalar_comfy(trabalho)),
        ("z-image", "Z-Image-Turbo", lambda: _instalar_pesos(trabalho)),
        ("workflow", "Workflow", lambda: _gravar_workflow(trabalho)),
    )
    _marcar(rodando=True, erro=None, itens=catalogo(trabalho))
    try:
        for ident, nome, acao in passos:
            _marcar(etapa=ident, mensagem=f"Instalando {nome}")
            acao()
            _marcar(itens=catalogo(trabalho))
        registrar_licencas(trabalho)
        iniciar_comfy(trabalho)
        _marcar(rodando=False, etapa="pronto", mensagem="Dependências prontas. Os motores locais foram iniciados.", itens=catalogo(trabalho))
    except Exception as exc:
        _marcar(rodando=False, erro=str(exc), mensagem=str(exc), itens=catalogo(trabalho))
        raise


def iniciar_baixamento(trabalho: Path) -> dict:
    with _trava:
        if _estado["rodando"]:
            raise RuntimeError("o download já está em andamento")
        _estado["rodando"] = True
        _estado["erro"] = None
        _estado["mensagem"] = "Começando o download"
    thread = threading.Thread(target=_baixar_em_fundo, args=(trabalho,), daemon=True)
    thread.start()
    return estado_instalacao()


def _baixar_em_fundo(trabalho: Path) -> None:
    try:
        baixar(trabalho)
        conn = db.conectar(trabalho / "fabrica.sqlite")
        db.registrar_evento(conn, "Dependências locais baixadas e motores iniciados.", etapa="dependencias")
    except Exception as exc:
        conn = db.conectar(trabalho / "fabrica.sqlite")
        db.registrar_evento(conn, "Download parou: " + str(exc), etapa="dependencias")
