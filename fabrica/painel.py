"""Painel local: passo atual, motores e histórico."""

from __future__ import annotations

import json
import mimetypes
import platform
import re
import shutil
import threading
import urllib.error
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

from fabrica import aprovacao, db, dependencias, fila, licencas
from fabrica.biblia import BibliaInvalida, carregar
from fabrica.config import ROOT, carregar_config, garantir_pastas, pasta_video
from fabrica.pipeline import rodar

PAINEL = Path(__file__).resolve().parent / "painel"
ID_VIDEO = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$")
MIDIA = {
    "roteiro.md": "text/markdown; charset=utf-8",
    "descricao.txt": "text/plain; charset=utf-8",
    "legendas.srt": "text/plain; charset=utf-8",
    "metadados.json": "application/json",
    "revisao-cenas.json": "application/json",
    "thumb.jpg": "image/jpeg",
    "video.mp4": "video/mp4",
    "narracao.wav": "audio/wav",
}

PASSOS = (
    ("roteiro", "Roteiro", "A fábrica escreve a história no Ollama local."),
    ("aprovacao_roteiro", "Sua leitura", "Nada de voz ou imagem antes da sua aprovação."),
    ("voz", "Voz", "Cada bloco vira um WAV com o motor local."),
    ("imagem", "Cenas", "O ComfyUI desenha uma imagem por bloco."),
    ("revisao", "Revisão", "Cena vazia, fora de proporção ou repetida é refeita."),
    ("montagem", "Montagem", "O FFmpeg junta imagem, narração, legenda e volume."),
    ("pacote", "Pacote", "Saem título, descrição, capítulos e thumbnail."),
    ("aprovacao_video", "Sua aprovação", "Assista ao vídeo. O YouTube só entra depois disso."),
)

ESTADO_PASSO = {
    "rascunho": "roteiro",
    "roteiro_pronto": "aprovacao_roteiro",
    "roteiro_aprovado": "voz",
    "voz_pronta": "imagem",
    "cenas_prontas": "revisao",
    "revisao_ok": "montagem",
    "montado": "pacote",
    "pacote_pronto": "aprovacao_video",
    "video_aprovado": "aprovacao_video",
}

ROTULO = {
    "rascunho": "Ainda não começou",
    "roteiro_pronto": "Esperando você ler o roteiro",
    "roteiro_aprovado": "Roteiro aprovado",
    "voz_pronta": "Voz pronta",
    "cenas_prontas": "Cenas prontas",
    "revisao_ok": "Revisão ok",
    "montado": "Vídeo montado",
    "pacote_pronto": "Esperando você assistir",
    "video_aprovado": "Vídeo aprovado",
    "falhou": "Parou com erro",
}


def _local_responde(url: str) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=1.5) as resposta:
            return 200 <= resposta.status < 500
    except (urllib.error.URLError, TimeoutError, ValueError):
        return False


def _kokoro_instalado() -> bool:
    try:
        import kokoro  # noqa: F401
    except ImportError:
        return False
    return True


def _arquivo(pasta: Path, nome: str) -> bool:
    caminho = pasta / nome
    return caminho.exists() and caminho.stat().st_size > 0


class FabricaPainel:
    def __init__(self, trabalho: Path) -> None:
        self.trabalho = garantir_pastas(trabalho)
        self.trava = threading.Lock()
        self.rodando: str | None = None
        self.ultimo_erro: str | None = None

    def conexao(self):
        return db.conectar(self.trabalho / "fabrica.sqlite")

    def preparar(self) -> dict:
        origem = ROOT / "exemplos" / "canal.json"
        destino = self.trabalho / "biblia" / "canal.json"
        if not destino.exists():
            destino.write_text(origem.read_text(encoding="utf-8"), encoding="utf-8")
        conn = self.conexao()
        for nome in ("kokoro", "z-image-turbo"):
            licencas.registrar(conn, nome=nome, licenca="Apache-2.0", uso_comercial=True)
        db.registrar_evento(conn, "Bíblia de exemplo e licenças Apache 2.0 registradas.", etapa="preparo")
        return self.retrato()

    def retrato(self, video_id: str | None = None) -> dict:
        dependencias.aplicar_ambiente(self.trabalho)
        config = carregar_config(self.trabalho)
        conn = self.conexao()
        biblia = None
        biblia_erro = None
        try:
            biblia = carregar(self.trabalho / "biblia" / "canal.json")
        except BibliaInvalida as exc:
            biblia_erro = str(exc)
        videos = []
        for linha in db.listar_videos(conn):
            videos.append(self._video(linha))
        atual = None
        if video_id:
            atual = next((item for item in videos if item["id"] == video_id), None)
        elif self.rodando:
            atual = next((item for item in videos if item["id"] == self.rodando), None)
        elif videos:
            atual = videos[0]
        motores = [
            {
                "nome": "Ollama",
                "ok": _local_responde(config["ollama_url"].rstrip("/") + "/api/tags"),
                "para": "escrever o roteiro",
            },
            {
                "nome": "Kokoro",
                "ok": _kokoro_instalado(),
                "para": "gravar a narração",
            },
            {
                "nome": "ComfyUI",
                "ok": _local_responde(config["comfyui_url"].rstrip("/") + "/system_stats"),
                "para": "desenhar as cenas",
            },
            {
                "nome": "Workflow",
                "ok": Path(config["workflow"]).exists(),
                "para": "dizer ao ComfyUI onde entra o texto da cena",
            },
            {
                "nome": "FFmpeg",
                "ok": shutil.which("ffmpeg") is not None,
                "para": "montar o vídeo e conferir o volume",
            },
        ]
        licencas_ok = {linha["nome"]: bool(linha["uso_comercial"]) for linha in db.listar_licencas(conn)}
        return {
            "modo": config["modo"],
            "trabalho": str(self.trabalho),
            "rodando": self.rodando,
            "ultimo_erro": self.ultimo_erro,
            "biblia": None
            if biblia is None
            else {
                "nome": biblia["nome"],
                "formato": biblia["formato"],
                "frase": biblia.get("frase", ""),
            },
            "biblia_erro": biblia_erro,
            "preparado": biblia is not None and licencas_ok.get("kokoro") and licencas_ok.get("z-image-turbo"),
            "motores": motores,
            "licencas": [
                {"nome": linha["nome"], "licenca": linha["licenca"], "comercial": bool(linha["uso_comercial"])}
                for linha in db.listar_licencas(conn)
            ],
            "passos": [{"id": pid, "nome": nome, "explica": explica} for pid, nome, explica in PASSOS],
            "videos": videos,
            "atual": atual,
            "eventos": [dict(linha) for linha in db.listar_eventos(conn, atual["id"] if atual else None)],
            "historico": [dict(linha) for linha in db.listar_eventos(conn)],
            "dependencias": dependencias.catalogo(self.trabalho),
            "instalacao": dependencias.estado_instalacao(),
            "gpu": dependencias.placa(),
        }

    def _video(self, linha) -> dict:
        pasta = self.trabalho / "producao" / linha["id"]
        estado = linha["estado"]
        passo = linha["etapa_falha"] if estado == "falhou" else ESTADO_PASSO.get(estado, estado)
        return {
            "id": linha["id"],
            "estado": estado,
            "rotulo": ROTULO.get(estado, estado),
            "passo": passo,
            "etapa_falha": linha["etapa_falha"],
            "motivo_falha": linha["motivo_falha"],
            "titulo": linha["titulo"],
            "estrutura": linha["estrutura"],
            "lugar": linha["lugar"],
            "gancho": linha["gancho"],
            "criado_em": linha["criado_em"],
            "aprovado_roteiro_em": linha["aprovado_roteiro_em"],
            "aprovado_video_em": linha["aprovado_video_em"],
            "arquivos": {
                "roteiro": _arquivo(pasta, "roteiro.md"),
                "narracao": _arquivo(pasta, "narracao.wav"),
                "video": _arquivo(pasta, "video.mp4"),
                "thumb": _arquivo(pasta, "thumb.jpg"),
                "descricao": _arquivo(pasta, "descricao.txt"),
            },
        }

    def iniciar_ensaio(self, video_id: str) -> dict:
        if not ID_VIDEO.match(video_id):
            raise ValueError("id do vídeo inválido")
        with self.trava:
            if self.rodando:
                raise RuntimeError(f"já existe um ensaio em andamento: {self.rodando}")
            self.rodando = video_id
            self.ultimo_erro = None
        thread = threading.Thread(target=self._rodar, args=(video_id,), daemon=True)
        thread.start()
        return {"ok": True, "id": video_id}

    def _rodar(self, video_id: str) -> None:
        conn = self.conexao()
        try:
            config = carregar_config(self.trabalho)
            db.registrar_evento(conn, "Ensaio iniciado.", video_id=video_id, etapa="ensaio")
            estado = rodar(conn, config, self.trabalho, video_id)
            db.registrar_evento(conn, f"Ensaio parou em {estado}.", video_id=video_id, etapa=estado)
        except Exception as exc:
            self.ultimo_erro = str(exc)
            video = db.obter_video(conn, video_id)
            if video is not None and video["estado"] != "falhou":
                etapa = fila.etapa_atual(conn, video_id)
                fila.falhar(conn, video_id, etapa if etapa else "roteiro", str(exc))
            else:
                db.registrar_evento(conn, str(exc), video_id=video_id, etapa="ensaio")
        finally:
            with self.trava:
                self.rodando = None

    def aprovar(self, video_id: str, tipo: str, marca: str) -> dict:
        if not ID_VIDEO.match(video_id):
            raise ValueError("id do vídeo inválido")
        pasta = pasta_video(video_id, self.trabalho)
        aprovacao.gravar(pasta, tipo, marca)
        conn = self.conexao()
        db.registrar_evento(conn, f"Aprovação de {tipo} registrada.", video_id=video_id, etapa=tipo)
        return {"ok": True}


def _json(handler: BaseHTTPRequestHandler, codigo: int, dados: dict) -> None:
    corpo = json.dumps(dados, ensure_ascii=False).encode()
    handler.send_response(codigo)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(corpo)))
    handler.end_headers()
    handler.wfile.write(corpo)


def _origem_permitida(handler: BaseHTTPRequestHandler) -> bool:
    sitio = handler.headers.get("Sec-Fetch-Site")
    return sitio in (None, "same-origin", "none")


def criar_handler(painel: FabricaPainel):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, formato: str, *args) -> None:
            return

        def do_GET(self) -> None:
            caminho = urlparse(self.path).path
            if caminho in ("/", "/index.html"):
                self._arquivo(PAINEL / "index.html", "text/html; charset=utf-8")
                return
            if caminho.startswith("/painel/"):
                alvo = (PAINEL / caminho.removeprefix("/painel/")).resolve()
                if PAINEL.resolve() not in alvo.parents and alvo != PAINEL.resolve():
                    self.send_error(404)
                    return
                tipo = mimetypes.guess_type(alvo.name)[0] or "application/octet-stream"
                self._arquivo(alvo, tipo)
                return
            if caminho == "/api/painel":
                _json(self, 200, painel.retrato())
                return
            if caminho.startswith("/api/video/"):
                video_id = unquote(caminho.removeprefix("/api/video/"))
                if not ID_VIDEO.match(video_id):
                    _json(self, 400, {"erro": "id inválido"})
                    return
                _json(self, 200, painel.retrato(video_id))
                return
            if caminho.startswith("/midia/"):
                self._midia(caminho)
                return
            self.send_error(404)

        def do_POST(self) -> None:
            if not _origem_permitida(self):
                _json(self, 403, {"erro": "pedido de outra origem recusado"})
                return
            tamanho = int(self.headers.get("Content-Length", "0"))
            bruto = self.rfile.read(tamanho) if tamanho else b"{}"
            try:
                dados = json.loads(bruto.decode() or "{}")
            except json.JSONDecodeError:
                _json(self, 400, {"erro": "JSON inválido"})
                return
            try:
                if self.path == "/api/preparar":
                    _json(self, 200, painel.preparar())
                    return
                if self.path == "/api/baixar":
                    _json(self, 200, dependencias.iniciar_baixamento(painel.trabalho))
                    return
                if self.path == "/api/ensaio":
                    _json(self, 200, painel.iniciar_ensaio(str(dados.get("id", "")).strip()))
                    return
                if self.path == "/api/aprovar":
                    painel.aprovar(
                        str(dados.get("id", "")).strip(),
                        str(dados.get("tipo", "")).strip(),
                        str(dados.get("marca", "")).strip(),
                    )
                    _json(self, 200, {"ok": True})
                    return
            except (ValueError, RuntimeError, aprovacao.AprovacaoAusente) as exc:
                _json(self, 400, {"erro": str(exc)})
                return
            self.send_error(404)

        def _arquivo(self, caminho: Path, tipo: str) -> None:
            if not caminho.is_file():
                self.send_error(404)
                return
            corpo = caminho.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)

        def _midia(self, caminho: str) -> None:
            partes = [unquote(parte) for parte in caminho.split("/") if parte]
            if len(partes) != 3 or partes[0] != "midia" or not ID_VIDEO.match(partes[1]):
                self.send_error(404)
                return
            nome = partes[2]
            if nome not in MIDIA and not re.fullmatch(r"cena-\d{2}\.png", nome):
                self.send_error(404)
                return
            pasta = (painel.trabalho / "producao" / partes[1]).resolve()
            if nome.startswith("cena-"):
                alvo = (pasta / "cenas" / nome.replace("cena-", "")).resolve()
            else:
                alvo = (pasta / nome).resolve()
            if pasta not in alvo.parents:
                self.send_error(404)
                return
            tipo = MIDIA.get(nome, "image/png")
            self._arquivo(alvo, tipo)

    return Handler


class ServidorPainel(ThreadingHTTPServer):
    # No Windows, SO_REUSEADDR deixa outro processo ocupar a mesma porta.
    allow_reuse_address = platform.system() != "Windows"


def abrir_servidor(trabalho: Path, host: str = "127.0.0.1", porta: int = 8765):
    painel = FabricaPainel(trabalho)
    ultimo_erro: OSError | None = None
    for candidata in range(porta, porta + 20):
        try:
            servidor = ServidorPainel((host, candidata), criar_handler(painel))
            return servidor, candidata
        except OSError as exc:
            ultimo_erro = exc
    raise RuntimeError("não achei uma porta livre para o painel") from ultimo_erro


def servir(trabalho: Path, host: str = "127.0.0.1", porta: int = 8765, abrir: bool = True) -> None:
    servidor, escolhida = abrir_servidor(trabalho, host, porta)
    url = f"http://{host}:{escolhida}/"
    if escolhida != porta:
        print(f"A porta {porta} já estava ocupada. Painel da fábrica em {url}")
    else:
        print(f"Painel da fábrica em {url}")
    if abrir:
        webbrowser.open(url)
    servidor.serve_forever()
