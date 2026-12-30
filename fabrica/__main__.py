"""Comando da fábrica. A primeira versão só ensaia."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys

from fabrica import aprovacao, db, dependencias, licencas
from fabrica.biblia import BibliaInvalida, carregar
from fabrica.config import ConfiguracaoRecusada, carregar_config, garantir_pastas, pasta_video, trabalho_atual
from fabrica.montagem import MontagemFalhou
from fabrica.painel import servir
from fabrica.pipeline import rodar
from fabrica.roteiro import MotorLocalAusente
from fabrica.voz import VozIndisponivel


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="fabrica",
        description="Fábrica local. Sem comando, abre o painel.",
    )
    sub = parser.add_subparsers(dest="comando")

    sub.add_parser("iniciar", help="cria as pastas de trabalho")
    painel = sub.add_parser("painel", help="abre a tela local da fábrica")
    painel.add_argument("--porta", type=int, default=8765)
    painel.add_argument("--sem-navegador", action="store_true")
    sub.add_parser("baixar", help="baixa as dependências locais que faltam")

    lic = sub.add_parser("licenca", help="registra uma licença")
    lic.add_argument("--nome", required=True)
    lic.add_argument("--licenca", required=True)
    lic.add_argument("--comercial", choices=("sim", "nao"), required=True)

    ensaio = sub.add_parser("ensaio", help="roda o ensaio até a próxima aprovação")
    ensaio.add_argument("--id", required=True)

    aprovar = sub.add_parser("aprovar", help="grava a sua aprovação")
    aprovar.add_argument("--id", required=True)
    aprovar.add_argument("--tipo", choices=("roteiro", "video"), required=True)
    aprovar.add_argument("--marca", required=True)

    status = sub.add_parser("status", help="mostra o estado do vídeo")
    status.add_argument("--id", required=True)

    args = parser.parse_args(argv)
    if args.comando is None:
        args.comando = "painel"
        args.porta = 8765
        args.sem_navegador = False
    try:
        trabalho = garantir_pastas(trabalho_atual())
        dependencias.aplicar_ambiente(trabalho)
        if args.comando == "baixar":
            dependencias.baixar(trabalho)
            print(dependencias.estado_instalacao()["mensagem"])
            return 0
        if args.comando == "painel":
            servir(trabalho, porta=args.porta, abrir=not args.sem_navegador)
            return 0
        config = carregar_config(trabalho)
        conn = db.conectar(trabalho / "fabrica.sqlite")
        if args.comando == "iniciar":
            print(trabalho)
            return 0
        if args.comando == "licenca":
            licencas.registrar(
                conn,
                nome=args.nome,
                licenca=args.licenca,
                uso_comercial=args.comercial == "sim",
            )
            print(args.nome)
            return 0
        if args.comando == "aprovar":
            pasta = pasta_video(args.id, trabalho)
            caminho = aprovacao.gravar(pasta, args.tipo, args.marca)
            print(caminho)
            return 0
        if args.comando == "status":
            video = db.obter_video(conn, args.id)
            if video is None:
                print("vídeo inexistente", file=sys.stderr)
                return 1
            print(json.dumps(dict(video), ensure_ascii=False, indent=2))
            return 0
        if args.comando == "ensaio":
            carregar(trabalho / "biblia" / "canal.json")
            estado = rodar(conn, config, trabalho, args.id)
            print(estado)
            return 0 if estado != "falhou" else 2
    except (
        ConfiguracaoRecusada,
        BibliaInvalida,
        licencas.LicencaRecusada,
        aprovacao.AprovacaoAusente,
        MotorLocalAusente,
        VozIndisponivel,
        MontagemFalhou,
        ValueError,
        RuntimeError,
        subprocess.CalledProcessError,
    ) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
