# Fábrica Dark

Fábrica local para um canal dark de regras de terror. O modelo roda na sua máquina. Esta versão ensaia o vídeo até o pacote pronto e para duas vezes: uma para você ler o roteiro, outra para você assistir. O YouTube entra só depois desse primeiro vídeo aprovado.

O manual completo está em [MANUAL.md](MANUAL.md).

## Abrir o painel

No Windows, dê dois cliques em `abrir-painel.bat`.

No terminal:

```bash
python -m pip install -r requirements.txt
python -m fabrica painel
```

O painel abre no navegador. Nele você vê:

- o passo atual
- se Ollama, Kokoro, ComfyUI e FFmpeg estão ligados
- o histórico dos vídeos
- o que a fábrica acabou de fazer

Na primeira vez, use **Preparar bíblia e licenças**. Isso copia `exemplos/canal.json` e registra Kokoro e Z-Image-Turbo como Apache 2.0. Depois escolha um nome, como `video-001`, e rode o ensaio.

Quando o painel disser que o roteiro está pronto, leia o texto na própria tela. Se estiver bom, escreva sua marca e aprove. A fábrica só então grava a voz e as cenas. Quando o vídeo aparecer, assista e aprove do mesmo jeito.

## O que precisa estar ligado

- Ollama em `http://127.0.0.1:11434`, com o modelo `qwen3` ou o modelo gravado em `trabalho/config.json`
- Kokoro instalado no Python
- ComfyUI em `http://127.0.0.1:8188`
- o workflow em `trabalho/comfy-workflow.json`, com um nó de texto chamado `FABRICA_PROMPT`
- FFmpeg

Sem esses motores o painel mostra o que falta e o ensaio para nessa etapa.

## Comandos

```bash
python -m fabrica iniciar
python -m fabrica ensaio --id video-001
python -m fabrica aprovar --id video-001 --tipo roteiro --marca "seu nome"
python -m fabrica status --id video-001
python -m fabrica painel
```

Os arquivos de cada vídeo ficam em `trabalho/producao/<id>/`. Essa pasta não entra no Git.

## Testes

Os testes não precisam de placa de vídeo:

```bash
python -m pytest
```

## Como ler o manual

1. Capítulo 3: o formato de regras.
2. Capítulo 5: licença de cada modelo, antes de baixar.
3. Capítulo 25: a ordem do código. Esta versão cobre as etapas 1 a 14.
