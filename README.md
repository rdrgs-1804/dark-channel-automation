# Fábrica Dark

Fábrica local para um canal dark de regras de terror. O modelo roda na sua máquina. Um ensaio gera o roteiro, a voz, as cenas e o vídeo sem pausa de aprovação. O YouTube ainda não entra nesta versão.

O passo a passo para rodar está em [COMO-RODAR.md](COMO-RODAR.md). O manual completo está em [MANUAL.md](MANUAL.md).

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

Na primeira vez, use **Baixar o que falta**. A fábrica baixa FFmpeg, Ollama, Qwen3, Kokoro, ComfyUI e Z-Image-Turbo para a pasta `trabalho/`, confere a licença comercial e liga os motores locais. O download passa de 30 GB e precisa de internet só nessa hora. Depois use **Preparar bíblia e licenças**, escolha um nome, como `video-001`, e rode o ensaio.

Um clique em **Rodar ensaio** escreve o roteiro, grava a voz, desenha as cenas e monta o vídeo. O painel mostra o passo atual e o histórico.

## O que o download instala

- FFmpeg, para montar o vídeo
- Ollama e o modelo `qwen3`, para o roteiro
- Kokoro, com a voz `pf_dora`, para a narração
- ComfyUI e os pesos Apache 2.0 do Z-Image-Turbo, para as cenas
- o workflow em `trabalho/comfy-workflow.json`, com o nó `FABRICA_PROMPT`

Modelos sem licença comercial, como FLUX.2 klein 9B e FLUX dev, ficam de fora. A fábrica reconhece placa NVIDIA, Intel Arc ou AMD mesmo sem o comando `nvidia-smi`, baixa o ComfyUI dessa placa e mostra o nome no painel. Sem placa de vídeo, o download segue e a geração usa o processador.

O mesmo download também sai pelo terminal:

```bash
python -m fabrica baixar
```

## Comandos

```bash
python -m fabrica iniciar
python -m fabrica ensaio --id video-001
python -m fabrica status --id video-001
python -m fabrica painel
python -m fabrica baixar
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
