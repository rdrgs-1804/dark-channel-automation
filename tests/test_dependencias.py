from pathlib import Path

from fabrica import dependencias


def test_reconhece_placa_sem_nvidia_smi():
    assert dependencias.tipo_da_placa("Intel(R) Arc(TM) 140V GPU (16GB)") == "intel"
    assert dependencias.tipo_da_placa("AMD Radeon RX 7600") == "amd"
    assert dependencias.tipo_da_placa("NVIDIA GeForce RTX 4060") == "nvidia"
    assert dependencias.tipo_da_placa("Microsoft Basic Display Adapter") == "cpu"


def test_escolhe_a_placa_pelo_nome(monkeypatch):
    monkeypatch.setattr(dependencias, "_nomes_das_placas", lambda: ["Intel(R) Arc(TM) 140V GPU (16GB)"])
    dependencias._placa_cache = None
    escolhida = dependencias.placa()
    assert escolhida["tipo"] == "intel"
    assert escolhida["gpu"] is True
    dependencias._placa_cache = None


def test_comfy_incompleto_nao_conta_como_instalado(tmp_path):
    pasta = tmp_path / "ferramentas" / "comfyui" / "ComfyUI"
    pasta.mkdir(parents=True)
    (pasta / "readme.txt").write_text("parcial", encoding="utf-8")
    assert dependencias.comfy_raiz(tmp_path) is None


def test_extrai_pacote_7z(tmp_path):
    trabalho = tmp_path
    origem = trabalho / "origem"
    origem.mkdir()
    (origem / "main.py").write_text("print('ok')\n", encoding="utf-8")
    extrator = dependencias._extrator_7z(trabalho)
    arquivo = trabalho / "ferramentas" / "amostra.7z"
    import subprocess

    subprocess.run([str(extrator), "a", str(arquivo), str(origem / "main.py")], check=True, capture_output=True)
    destino = trabalho / "ferramentas" / "comfyui"
    dependencias._extrair(arquivo, destino)
    assert (destino / "main.py").read_text(encoding="utf-8") == "print('ok')\n"


def test_catalogo_mostra_o_que_falta(tmp_path):
    itens = {item["id"]: item for item in dependencias.catalogo(tmp_path)}
    assert itens["workflow"]["ok"] is False
    assert itens["z-image"]["ok"] is False
    assert "Apache" in itens["z-image"]["para"]


def test_bloqueia_modelo_sem_licenca_comercial():
    try:
        dependencias._recusar_bloqueado("flux.2 klein 9b")
    except RuntimeError as exc:
        assert "bloqueado" in str(exc)
    else:
        raise AssertionError("o modelo bloqueado passou")


def test_workflow_gravado_tem_o_no_do_prompt(tmp_path):
    dependencias._gravar_workflow(tmp_path)
    texto = (tmp_path / "comfy-workflow.json").read_text(encoding="utf-8")
    assert "FABRICA_PROMPT" in texto
    assert "z_image_turbo_bf16.safetensors" in texto
    assert dependencias.catalogo(tmp_path)[-1]["ok"] is True


def test_painel_lista_dependencias(tmp_path):
    from tests.test_painel import _pedido, _servidor
    import json

    servidor = _servidor(tmp_path)
    try:
        status, bruto = _pedido(servidor, "GET", "/api/painel")
        dados = json.loads(bruto)
        assert status == 200
        assert any(item["id"] == "ollama" for item in dados["dependencias"])
        assert dados["instalacao"]["rodando"] is False
    finally:
        servidor.shutdown()
