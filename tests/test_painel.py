import json
import threading
from http.client import HTTPConnection
from pathlib import Path

from fabrica.painel import FabricaPainel, ServidorPainel, abrir_servidor, criar_handler
from http.server import ThreadingHTTPServer


def _servidor(trabalho: Path):
    painel = FabricaPainel(trabalho)
    servidor = ThreadingHTTPServer(("127.0.0.1", 0), criar_handler(painel))
    thread = threading.Thread(target=servidor.serve_forever, daemon=True)
    thread.start()
    return servidor


def _pedido(servidor, metodo, caminho, corpo=None, cabecalhos=None):
    conexao = HTTPConnection("127.0.0.1", servidor.server_address[1], timeout=5)
    dados = None if corpo is None else json.dumps(corpo).encode()
    headers = {"Content-Type": "application/json"}
    if cabecalhos:
        headers.update(cabecalhos)
    conexao.request(metodo, caminho, body=dados, headers=headers)
    resposta = conexao.getresponse()
    bruto = resposta.read()
    conexao.close()
    return resposta.status, bruto


def test_painel_explica_o_estado_vazio(tmp_path):
    servidor = _servidor(tmp_path)
    try:
        status, bruto = _pedido(servidor, "GET", "/")
        assert status == 200
        assert "O que está acontecendo agora".encode() in bruto
        status, bruto = _pedido(servidor, "GET", "/api/painel")
        dados = json.loads(bruto)
        assert status == 200
        assert dados["videos"] == []
        assert dados["preparado"] is False
        assert dados["passos"][0]["nome"] == "Roteiro"
        assert "tipo" in dados["gpu"]
        assert "nome" in dados["gpu"]
    finally:
        servidor.shutdown()


def test_preparar_e_recusar_origem_externa(tmp_path):
    servidor = _servidor(tmp_path)
    try:
        status, _ = _pedido(
            servidor,
            "POST",
            "/api/preparar",
            {},
            {"Sec-Fetch-Site": "cross-site"},
        )
        assert status == 403
        status, bruto = _pedido(servidor, "POST", "/api/preparar", {}, {"Sec-Fetch-Site": "same-origin"})
        dados = json.loads(bruto)
        assert status == 200
        assert dados["preparado"] is True
        assert (tmp_path / "biblia" / "canal.json").exists()
    finally:
        servidor.shutdown()


def test_painel_usa_a_proxima_porta_livre(tmp_path):
    ocupado = ServidorPainel(("127.0.0.1", 0), criar_handler(FabricaPainel(tmp_path / "ocupado")))
    porta = ocupado.server_address[1]
    try:
        servidor, escolhida = abrir_servidor(tmp_path / "livre", porta=porta)
        try:
            assert escolhida != porta
            assert escolhida > porta
        finally:
            servidor.server_close()
    finally:
        ocupado.server_close()
