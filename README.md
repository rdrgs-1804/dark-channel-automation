# Fábrica Dark

Fábrica local para canal dark no YouTube. O manual está em [MANUAL.md](MANUAL.md). Esta versão implementa as etapas 1 a 14 do capítulo 25: modo ensaio do formato de regras, até o pacote pronto. YouTube, banner pela API e retenção ficam para depois do primeiro vídeo aprovado.

Os dados de trabalho ficam em `trabalho/`, fora do Git. O código fica no pacote `fabrica/`.

## Rodar

```bash
python3 -m pip install -r requirements.txt
python3 -m fabrica iniciar
cp exemplos/canal.json trabalho/biblia/canal.json
python3 -m fabrica licenca --nome kokoro --licenca Apache-2.0 --comercial sim
python3 -m fabrica licenca --nome z-image-turbo --licenca Apache-2.0 --comercial sim
python3 -m fabrica ensaio --id video-001
```

O ensaio para em `roteiro_pronto`. Leia `trabalho/producao/video-001/roteiro.md` e, se aprovar:

```bash
python3 -m fabrica aprovar --id video-001 --tipo roteiro --marca "seu nome"
python3 -m fabrica ensaio --id video-001
```

O segundo ensaio para em `pacote_pronto`. Assista ao vídeo e, se aprovar:

```bash
python3 -m fabrica aprovar --id video-001 --tipo video --marca "seu nome"
python3 -m fabrica ensaio --id video-001
```

## O que precisa estar ligado

- Ollama em `http://127.0.0.1:11434`, com o modelo da bíblia
- Kokoro instalado no Python, para a voz
- ComfyUI em `http://127.0.0.1:8188`, com o workflow em `trabalho/comfy-workflow.json` e um nó de texto chamado `FABRICA_PROMPT`
- FFmpeg

Sem GPU e sem esses motores locais, o ensaio para na etapa que depende deles. Os testes não precisam da placa:

```bash
python3 -m pytest
```

## Como ler o manual

1. Comece pelo formato de regras, no capítulo 3.
2. Confira licenças no capítulo 5 antes de baixar modelo.
3. O capítulo 25 é a ordem do código. O capítulo 21 é a montagem depois que o programa existir.
