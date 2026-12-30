"""Ensaio: do roteiro ao pacote, parando nas aprovações."""

from __future__ import annotations

import sqlite3
from pathlib import Path

from fabrica import aprovacao, db, fila, imagem, licencas, montagem, pacote, pauta, revisao, roteiro, trava, voz
from fabrica.biblia import carregar
from fabrica.config import pasta_video
from fabrica.gpu import TravaGpu


def _ficha_salva(pasta: Path) -> dict:
    return roteiro.ler_ficha((pasta / "roteiro.md").read_text(encoding="utf-8"))


def _anteriores(conn: sqlite3.Connection) -> list[dict]:
    saida = []
    for linha in db.videos_aprovados(conn):
        saida.append({chave: linha[chave] for chave in linha.keys()})
    return saida


def _referencias(trabalho: Path) -> list[str]:
    pasta = trabalho / "referencias"
    if not pasta.exists():
        return []
    return [caminho.read_text(encoding="utf-8") for caminho in sorted(pasta.glob("*.txt"))]


def rodar(
    conn: sqlite3.Connection,
    config: dict,
    trabalho: Path,
    video_id: str,
    *,
    gerar_roteiro=None,
    sintetizar=None,
    gerar_imagem=None,
) -> str:
    biblia = carregar(trabalho / "biblia" / "canal.json")
    db.criar_video(conn, video_id)
    pasta = pasta_video(video_id, trabalho)
    video = db.obter_video(conn, video_id)
    assert video is not None
    if video["estado"] == "falhou":
        retomada = {
            "roteiro": "rascunho",
            "voz": "roteiro_aprovado",
            "imagem": "voz_pronta",
            "revisao": "cenas_prontas",
            "montagem": "revisao_ok",
            "pacote": "montado",
        }
        db.mudar_estado(conn, video_id, retomada.get(video["etapa_falha"] or "roteiro", "rascunho"))
        video = db.obter_video(conn, video_id)

    if video["estado"] == "rascunho":
        if fila.arquivo_integro(pasta / "roteiro.md"):
            try:
                roteiro.ler_ficha((pasta / "roteiro.md").read_text(encoding="utf-8"))
            except ValueError:
                (pasta / "roteiro.md").replace(pasta / "roteiro-sem-ficha.md")
        if not fila.arquivo_integro(pasta / "roteiro.md"):
            ideia = pauta.escolher(biblia, _anteriores(conn))
            pauta.gravar(pasta, ideia)
            with TravaGpu(trabalho / "fila" / "gpu.lock"):
                texto = (gerar_roteiro or roteiro.gerar_texto)(
                    config, roteiro.prompt_roteiro(biblia, ideia["estrutura"], ideia)
                )
            (pasta / "roteiro.md").write_text(texto, encoding="utf-8")
        ficha = _ficha_salva(pasta)
        motivos = trava.avaliar(ficha, _anteriores(conn), biblia["limiares"], _referencias(trabalho))
        if motivos:
            recusado = pasta / "roteiro.md"
            if recusado.exists():
                recusado.replace(pasta / "roteiro-recusado.md")
            fila.falhar(conn, video_id, "roteiro", "trava: " + ", ".join(motivos))
            return "falhou"
        db.gravar_ficha(conn, video_id, ficha)
        db.mudar_estado(conn, video_id, "roteiro_pronto")
        db.registrar_evento(conn, "Roteiro pronto. Leia e aprove antes da voz.", video_id=video_id, etapa="roteiro")
        video = db.obter_video(conn, video_id)

    if video["estado"] == "roteiro_pronto":
        try:
            aprovacao.exigir(pasta, "roteiro")
        except aprovacao.AprovacaoAusente:
            return "roteiro_pronto"
        conn.execute(
            "UPDATE videos SET aprovado_roteiro_em = datetime('now') WHERE id = ?",
            (video_id,),
        )
        conn.commit()
        db.mudar_estado(conn, video_id, "roteiro_aprovado")
        db.registrar_evento(conn, "Roteiro aprovado. A voz pode começar.", video_id=video_id, etapa="aprovacao_roteiro")
        video = db.obter_video(conn, video_id)

    if video["estado"] == "roteiro_aprovado":
        aprovacao.exigir(pasta, "roteiro")
        licencas.exigir_comercial(conn, config.get("voz_motor", "kokoro"))
        textos = roteiro.blocos((pasta / "roteiro.md").read_text(encoding="utf-8"))
        with TravaGpu(trabalho / "fila" / "gpu.lock"):
            voz.narrar(
                pasta,
                textos,
                biblia["voz"].get("nome", "pf_dora"),
                config.get("voz_motor", "kokoro"),
                sintetizar=sintetizar or voz.sintetizar_bloco,
            )
        db.mudar_estado(conn, video_id, "voz_pronta")
        db.registrar_evento(conn, "Narração gravada por bloco.", video_id=video_id, etapa="voz")
        video = db.obter_video(conn, video_id)

    if video["estado"] == "voz_pronta":
        licencas.exigir_comercial(conn, config.get("imagem_modelo", "z-image-turbo"))
        ficha = _ficha_salva(pasta)
        textos = roteiro.blocos((pasta / "roteiro.md").read_text(encoding="utf-8"))
        with TravaGpu(trabalho / "fila" / "gpu.lock"):
            for indice, bloco in enumerate(textos, start=1):
                destino = pasta / "cenas" / f"{indice:02d}.png"
                if gerar_imagem:
                    if not fila.arquivo_integro(destino):
                        gerar_imagem(destino, bloco)
                else:
                    imagem.gerar_cena(
                        config, biblia, destino, ficha["lugar"], ficha["personagens"], bloco
                    )
        db.mudar_estado(conn, video_id, "cenas_prontas")
        db.registrar_evento(conn, "Cenas geradas.", video_id=video_id, etapa="imagem")
        video = db.obter_video(conn, video_id)

    if video["estado"] == "cenas_prontas":
        ficha = _ficha_salva(pasta)
        textos = roteiro.blocos((pasta / "roteiro.md").read_text(encoding="utf-8"))
        aprovadas = False
        for tentativa in range(4):
            cenas = sorted((pasta / "cenas").glob("*.png"))
            resultado = revisao.revisar_pasta(pasta, cenas)
            if resultado["ok"]:
                aprovadas = True
                break
            if tentativa == 3:
                break
            with TravaGpu(trabalho / "fila" / "gpu.lock"):
                for indice, item in enumerate(resultado["cenas"]):
                    if not item["problemas"]:
                        continue
                    destino = pasta / "cenas" / item["arquivo"]
                    if destino.exists():
                        destino.unlink()
                    bloco = textos[indice] if indice < len(textos) else textos[-1]
                    if gerar_imagem:
                        gerar_imagem(destino, bloco)
                    else:
                        imagem.gerar_cena(
                            config, biblia, destino, ficha["lugar"], ficha["personagens"], bloco
                        )
        if not aprovadas:
            fila.falhar(conn, video_id, "revisao", "cena reprovada depois de 3 tentativas")
            return "falhou"
        db.mudar_estado(conn, video_id, "revisao_ok")
        db.registrar_evento(conn, "Revisão das cenas passou.", video_id=video_id, etapa="revisao")
        video = db.obter_video(conn, video_id)

    if video["estado"] == "revisao_ok":
        textos = roteiro.blocos((pasta / "roteiro.md").read_text(encoding="utf-8"))
        wavs = sorted((pasta / "blocos").glob("*.wav"))
        legendas = montagem.escrever_legendas(pasta, textos, wavs)
        cenas = sorted((pasta / "cenas").glob("*.png"))
        montagem.montar(pasta, cenas, pasta / "narracao.wav", legendas)
        db.mudar_estado(conn, video_id, "montado")
        db.registrar_evento(conn, "Vídeo montado com legenda e volume conferido.", video_id=video_id, etapa="montagem")
        video = db.obter_video(conn, video_id)

    if video["estado"] == "montado":
        ficha = _ficha_salva(pasta)
        textos = roteiro.blocos((pasta / "roteiro.md").read_text(encoding="utf-8"))
        wavs = sorted((pasta / "blocos").glob("*.wav"))
        duracoes = [montagem.duracao_wav(wav) for wav in wavs]
        cenas = sorted((pasta / "cenas").glob("*.png"))
        pacote.gerar(pasta, ficha, textos, duracoes, cenas[0])
        db.mudar_estado(conn, video_id, "pacote_pronto")
        db.registrar_evento(conn, "Pacote pronto. Assista ao vídeo antes de aprovar.", video_id=video_id, etapa="pacote")
        video = db.obter_video(conn, video_id)

    if video["estado"] == "pacote_pronto":
        try:
            aprovacao.exigir(pasta, "video")
        except aprovacao.AprovacaoAusente:
            return "pacote_pronto"
        conn.execute(
            "UPDATE videos SET aprovado_video_em = datetime('now') WHERE id = ?",
            (video_id,),
        )
        conn.commit()
        db.mudar_estado(conn, video_id, "video_aprovado")
        db.registrar_evento(conn, "Vídeo aprovado. O envio ao YouTube ainda não faz parte desta versão.", video_id=video_id, etapa="aprovacao_video")
        return "video_aprovado"

    return db.obter_video(conn, video_id)["estado"]
