from pathlib import Path

from fabrica import dependencias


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
