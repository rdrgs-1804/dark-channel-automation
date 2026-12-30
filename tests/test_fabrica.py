import json
import math
import shutil
import struct
import wave
from pathlib import Path

import pytest
from PIL import Image

from fabrica import db, licencas, montagem, roteiro, trava, voz
from fabrica.biblia import BibliaInvalida, carregar
from fabrica.config import ConfiguracaoRecusada, carregar_config, garantir_pastas, recusar_ia_externa
from fabrica.gpu import TravaGpu
from fabrica.pipeline import rodar

RAIZ = Path(__file__).resolve().parent.parent
BIBLIA = json.loads((RAIZ / "exemplos" / "canal.json").read_text(encoding="utf-8"))


def _wav(caminho: Path, segundos: float = 0.4, freq: float = 220, amp: int = 4000) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    taxa = 24000
    with wave.open(str(caminho), "wb") as saida:
        saida.setnchannels(1)
        saida.setsampwidth(2)
        saida.setframerate(taxa)
        quadros = bytearray()
        for i in range(int(taxa * segundos)):
            amostra = int(amp * math.sin(2 * math.pi * freq * i / taxa))
            quadros += struct.pack("<h", amostra)
        saida.writeframes(quadros)


def _png(caminho: Path, cor: tuple[int, int, int]) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    imagem = Image.new("RGB", (1280, 720), cor)
    pixels = imagem.load()
    for y in range(720):
        for x in range(0, 1280, 3):
            pixels[x, y] = (
                (cor[0] + x) % 256,
                (cor[1] + y) % 256,
                (cor[2] + x + y) % 256,
            )
    imagem.save(caminho)


def _roteiro(estrutura: str, lugar: str, ameaca: str, desfecho: str, gancho: str, titulo: str) -> str:
    return "\n".join(
        [
            f"estrutura: {estrutura}",
            f"lugar: {lugar}",
            "personagens: a mãe, o cachorro",
            f"ameaca: {ameaca}",
            f"desfecho: {desfecho}",
            f"gancho: {gancho}",
            f"titulo: {titulo}",
            "",
            "[BLOCO 1]",
            gancho + " A casa ficou quieta cedo demais.",
            "[BLOCO 2]",
            "O cachorro parou na porta e não quis entrar.",
            "[BLOCO 3]",
            "De manhã o sal ainda estava no umbral.",
        ]
    )


def test_recusa_chave_externa():
    with pytest.raises(ConfiguracaoRecusada):
        recusar_ia_externa({"OPENAI_API_KEY": "sk-teste"})


def test_comando_sobe(tmp_path, monkeypatch):
    monkeypatch.setenv("FABRICA_TRABALHO", str(tmp_path))
    garantir_pastas(tmp_path)
    config = carregar_config(tmp_path)
    assert config["modo"] == "ensaio"


def test_video_muda_de_estado(tmp_path):
    conn = db.conectar(tmp_path / "fabrica.sqlite")
    db.criar_video(conn, "v1")
    assert db.obter_video(conn, "v1")["estado"] == "rascunho"
    db.mudar_estado(conn, "v1", "roteiro_pronto")
    assert db.obter_video(conn, "v1")["estado"] == "roteiro_pronto"


def test_licenca_nao_comercial(tmp_path):
    conn = db.conectar(tmp_path / "fabrica.sqlite")
    licencas.registrar(conn, nome="flux-9b", licenca="nao-comercial", uso_comercial=False)
    with pytest.raises(licencas.LicencaRecusada, match="não permite uso comercial"):
        licencas.exigir_comercial(conn, "flux-9b")


def test_bloco_nao_narra_marca_do_modelo():
    texto = "\n".join(
        [
            "[BLOCO 1]",
            "*Texto / Think*",
            "Você mora na casa.",
            "[BLOCO 2]",
            "*Texto / Think*",
            "O cachorro late.",
            "---",
            "*Fim do roteiro. Duração estimada: 12 minutos.*",
        ]
    )
    assert roteiro.blocos(texto) == ["Você mora na casa.", "O cachorro late."]


def test_ficha_aceita_markdown_do_modelo():
    texto = "\n".join(
        [
            "**estrutura: lista**",
            "**lugar: a casa**",
            "**personagens: a mãe, o cachorro**",
            "**ameaça:** A lanterna imita a avó.",
            "**desfecho:** A mãe usa sal no umbral.",
            '**gancho:** "A luz da cozinha falou com a avó."',
            "**titulo:** *A Lanterna Vermelha da Cozinha*",
            "",
            "[BLOCO 1]",
            "Você mora na casa.",
        ]
    )
    ficha = roteiro.ler_ficha(texto)
    assert ficha["estrutura"] == "lista"
    assert ficha["ameaca"] == "A lanterna imita a avó."
    assert ficha["titulo"] == "A Lanterna Vermelha da Cozinha"
    assert ficha["gancho"] == "A luz da cozinha falou com a avó."


def test_biblia_incompleta(tmp_path):
    caminho = tmp_path / "canal.json"
    caminho.write_text("{}", encoding="utf-8")
    with pytest.raises(BibliaInvalida):
        carregar(caminho)
    carregar(RAIZ / "exemplos" / "canal.json")


def test_segunda_trava_espera(tmp_path):
    caminho = tmp_path / "gpu.lock"
    with TravaGpu(caminho):
        with pytest.raises(TimeoutError):
            with TravaGpu(caminho, espera=0.01, limite=0.05):
                pass


def test_trava_recusa_igual_e_aceita_diferente():
    limiares = BIBLIA["limiares"]
    base = {
        "estrutura": "lista",
        "lugar": "a casa",
        "ameaca": "a voz da mãe",
        "desfecho": "o sal segurou",
        "gancho": "Se a sua mãe chamar da cozinha depois da meia-noite, não responda.",
        "titulo": "Se a sua mãe chamar da cozinha… NÃO RESPONDA",
        "roteiro": "texto longo da primeira história sobre a cozinha e o sal no umbral da porta",
    }
    igual = dict(base)
    assert "trio" in trava.avaliar(igual, [base], limiares)
    diferente = {
        "estrutura": "noite",
        "lugar": "a casa",
        "ameaca": "o rádio da sala",
        "desfecho": "o primo desligou o rádio",
        "gancho": "Se o rádio ligar sozinho às três da manhã, tire a pilha.",
        "titulo": "Se o rádio ligar sozinho… TIRE A PILHA",
        "roteiro": "outra história, agora sobre o rádio, a pilha e o primo que dormia na sala",
    }
    assert trava.avaliar(diferente, [base], limiares) == []
    copiado = dict(diferente)
    copiado["roteiro"] = "um dois tres quatro cinco seis sete oito nove dez onze doze treze"
    referencia = "antes um dois tres quatro cinco seis sete oito nove dez onze doze depois"
    assert "copia" in trava.avaliar(copiado, [], limiares, [referencia])


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg ainda não está no PATH")
def test_ensaio_segue_sem_aprovacao(tmp_path):
    trabalho = garantir_pastas(tmp_path)
    (trabalho / "biblia" / "canal.json").write_text(json.dumps(BIBLIA), encoding="utf-8")
    conn = db.conectar(trabalho / "fabrica.sqlite")
    licencas.registrar(conn, nome="kokoro", licenca="Apache-2.0", uso_comercial=True)
    licencas.registrar(conn, nome="z-image-turbo", licenca="Apache-2.0", uso_comercial=True)

    def gerar(_config, _prompt):
        return _roteiro("lista", "a casa", "a voz", "o sal", "Se a porta abrir, não saia.", "Se a porta abrir… NÃO SAIA")

    def sintetizar(_texto, destino, _voz, _motor):
        _wav(destino)

    cores = [(20, 20, 40), (40, 20, 20), (20, 40, 20)]

    def imagem(destino, _bloco):
        _png(destino, cores[int(destino.stem) % 3])

    estado = rodar(
        conn,
        {"voz_motor": "kokoro", "imagem_modelo": "z-image-turbo"},
        trabalho,
        "v1",
        gerar_roteiro=gerar,
        sintetizar=sintetizar,
        gerar_imagem=imagem,
    )
    assert estado == "video_aprovado"
    assert (trabalho / "producao" / "v1" / "narracao.wav").exists()


def test_refaz_so_o_bloco_apagado(tmp_path):
    pasta = tmp_path / "video"
    chamadas = []

    def sintetizar(texto, destino, _voz, _motor):
        chamadas.append(destino.name)
        _wav(destino)

    textos = ["um", "dois", "tres"]
    voz.narrar(pasta, textos, "pf_dora", "kokoro", sintetizar=sintetizar)
    (pasta / "blocos" / "02.wav").unlink()
    chamadas.clear()
    voz.narrar(pasta, textos, "pf_dora", "kokoro", sintetizar=sintetizar)
    assert chamadas == ["02.wav"]
    assert (pasta / "blocos" / "01.wav").exists()
    assert (pasta / "blocos" / "03.wav").exists()


def test_legenda_escapa_caminho_do_windows():
    assert montagem.caminho_no_filtro(r"C:\Users\Dell\legendas.srt") == r"C\:/Users/Dell/legendas.srt"


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg ainda não está no PATH")
def test_loudness_corrige_wav_alto(tmp_path):
    pasta = tmp_path / "video"
    pasta.mkdir()
    _png(pasta / "cena.png", (30, 20, 40))
    _wav(pasta / "narracao.wav", segundos=4, amp=20000)
    legendas = pasta / "legendas.srt"
    legendas.write_text("1\n00:00:00,000 --> 00:00:04,000\nA casa ficou quieta.\n", encoding="utf-8")
    montagem.montar(pasta, [pasta / "cena.png"], pasta / "narracao.wav", legendas)
    medida = montagem.medir_loudness(pasta / "video.mp4")
    assert -15 <= medida["lufs"] <= -13
    assert medida["pico"] is None or medida["pico"] <= -1


def test_comando_iniciar(tmp_path, monkeypatch):
    destino = tmp_path / "trabalho"
    monkeypatch.setenv("FABRICA_TRABALHO", str(destino))
    from fabrica.__main__ import main

    assert main(["iniciar"]) == 0
    assert (destino / "biblia").is_dir()
    assert (destino / "producao").is_dir()


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg ainda não está no PATH")
def test_ensaio_completo_com_dubles(tmp_path):
    trabalho = garantir_pastas(tmp_path)
    (trabalho / "biblia" / "canal.json").write_text(json.dumps(BIBLIA), encoding="utf-8")
    conn = db.conectar(trabalho / "fabrica.sqlite")
    licencas.registrar(conn, nome="kokoro", licenca="Apache-2.0", uso_comercial=True)
    licencas.registrar(conn, nome="z-image-turbo", licenca="Apache-2.0", uso_comercial=True)
    cores = [(20, 20, 40), (40, 20, 20), (20, 40, 20)]

    def gerar(_config, _prompt):
        return _roteiro(
            "lista",
            "a casa",
            "a voz da mãe",
            "o sal segurou",
            "Se a sua mãe chamar da cozinha, não responda.",
            "Se a sua mãe chamar da cozinha… NÃO RESPONDA",
        )

    def sintetizar(_texto, destino, _voz, _motor):
        _wav(destino, segundos=0.6, amp=6000)

    def imagem(destino, bloco):
        _png(destino, cores[int(destino.stem) % 3])

    config = {"voz_motor": "kokoro", "imagem_modelo": "z-image-turbo"}
    pasta = trabalho / "producao" / "v1"
    estado = rodar(
        conn,
        config,
        trabalho,
        "v1",
        gerar_roteiro=gerar,
        sintetizar=sintetizar,
        gerar_imagem=imagem,
    )
    assert estado == "video_aprovado"
    assert (pasta / "video.mp4").exists()
    assert (pasta / "thumb.jpg").exists()
    medida = montagem.medir_loudness(pasta / "video.mp4")
    assert -15 <= medida["lufs"] <= -13
    # segunda execução não refaz o roteiro
    antes = (pasta / "roteiro.md").read_text(encoding="utf-8")
    rodar(conn, config, trabalho, "v1", gerar_roteiro=lambda *_: "não deveria gerar")
    assert (pasta / "roteiro.md").read_text(encoding="utf-8") == antes
