# Como rodar a Fábrica Dark

Este é o passo a passo para rodar o projeto no seu computador. O manual longo, com formato, licença e regras do canal, continua em [MANUAL.md](MANUAL.md).

A fábrica escreve o roteiro, grava a voz, desenha as cenas e monta o vídeo na sua máquina. Ela para duas vezes: para você ler o roteiro e para você assistir ao vídeo. Esta versão não publica no YouTube.

## 1. O que o computador precisa

- Windows 10 ou 11
- Python 3.10 ou mais novo, com a opção de adicionar o Python ao PATH marcada na instalação
- Internet na primeira vez, para baixar as ferramentas e os modelos
- Cerca de 45 GB livres no disco
- Uma placa NVIDIA, Intel Arc ou AMD, de preferência com 16 GB de memória. O comando `nvidia-smi` só existe em máquina NVIDIA. A fábrica reconhece Intel e AMD pelo próprio Windows
- Sem placa de vídeo o download ainda acontece, e a geração usa o processador, bem mais lenta

O painel mostra o nome da placa que encontrou. Não é preciso rodar `nvidia-smi` para começar.

## 2. Pegar o projeto

No Prompt de Comando:

```bat
cd %USERPROFILE%
git clone https://github.com/rdrgs-1804/dark-channel-automation.git
cd dark-channel-automation
```

Se o projeto já estiver na máquina:

```bat
cd %USERPROFILE%\dark-channel-automation
git pull
```

## 3. Abrir o painel

Dê dois cliques em `abrir-painel.bat`.

Ou, no Prompt de Comando, dentro da pasta do projeto:

```bat
python -m pip install -r requirements.txt
python -m fabrica painel
```

O painel abre no navegador. Deixe essa janela aberta enquanto usa a fábrica.

Se a porta 8765 já estiver ocupada, a fábrica usa a próxima porta livre e mostra o endereço novo na janela do Prompt.

## 4. Baixar o que falta

No painel, clique em **Baixar o que falta**.

A fábrica baixa para a pasta `trabalho/`:

- FFmpeg, para montar o vídeo
- Ollama e o modelo Qwen3, para o roteiro
- Kokoro, para a narração em português
- ComfyUI no pacote da sua placa, NVIDIA, Intel ou AMD, e os pesos do Z-Image-Turbo, para as cenas
- o 7-Zip, se ainda não estiver na máquina, para abrir o pacote do ComfyUI
- o workflow que liga o texto de cada cena

O download passa de 30 GB. O painel mostra o andamento. Espere a mensagem de que as dependências ficaram prontas.

O mesmo download também pode ser feito no terminal:

```bat
python -m fabrica baixar
```

Modelos sem licença comercial, como FLUX.2 klein 9B e FLUX dev, não entram nesse download.

## 5. Preparar a bíblia

Ainda no painel, clique em **Preparar bíblia e licenças**.

Isso copia a bíblia de exemplo e registra as licenças comerciais do Kokoro e do Z-Image-Turbo. A bíblia fica em `trabalho/biblia/canal.json`. Quando quiser outro nome de canal, lugares ou personagens, edite esse arquivo antes do primeiro roteiro.

## 6. Rodar o primeiro ensaio

No painel, deixe o nome `video-001` e clique em **Rodar ensaio**.

A fábrica escreve o roteiro e para. O estado aparece como **Esperando você ler o roteiro**.

## 7. Ler e aprovar o roteiro

Abra `video-001` no histórico. Leia o roteiro na própria tela.

Se estiver bom, escreva sua marca, por exemplo o seu nome, e clique em **Aprovar roteiro**.

Sem essa aprovação a fábrica não grava voz nem imagem.

Se o roteiro não servir, não aprove. Ajuste a bíblia e rode outro vídeo com outro nome.

## 8. Esperar voz, cenas e montagem

Depois da aprovação do roteiro, clique de novo em **Rodar ensaio** se a fábrica não continuar sozinha.

Ela grava a narração, desenha uma cena por bloco, revisa as imagens, monta o vídeo e gera título, descrição e thumbnail. No fim, o estado fica **Esperando você assistir**.

## 9. Assistir e aprovar o vídeo

Abra `video-001`, assista ao vídeo e veja a thumbnail.

Se estiver bom, escreva sua marca e clique em **Aprovar vídeo**.

O estado passa para **Vídeo aprovado**. O envio ao YouTube ainda não faz parte desta versão.

## 10. Onde ficam os arquivos

Cada vídeo fica em `trabalho/producao/video-001/`:

- `roteiro.md`: o texto
- `narracao.wav`: a voz
- `cenas/`: as imagens
- `video.mp4`: o vídeo montado
- `thumb.jpg`: a thumbnail
- `descricao.txt`: a descrição
- `aprovacao-roteiro.json` e `aprovacao-video.json`: as suas aprovações

Essa pasta não entra no Git.

## 11. Se algo parar

O painel mostra o motivo no vídeo e no histórico.

- **Ollama não respondeu**: o download não terminou, ou o Ollama não está aberto. Rode de novo **Baixar o que falta**.
- **Placa Intel ou AMD e o roteiro ficou lento**: feche o Ollama que já estava aberto e rode **Baixar o que falta** de novo, para ele subir usando a placa.
- **Kokoro não está instalado**: o pacote da voz não entrou. Rode o download de novo.
- **ComfyUI não respondeu**: o ComfyUI não subiu. Rode o download de novo e espere o motor ligar.
- **não foi possível extrair o pacote**: o 7-Zip não abriu o arquivo. Rode **Baixar o que falta** de novo. A fábrica baixa o extrator e tenta outra vez.
- **A porta 8765 já estava ocupada**: use o endereço novo que a janela mostrou.
- **Faltam cerca de 45 GB livres**: libere espaço e tente outra vez.
- **Parou com erro**: abra o vídeo e clique em **Retomar este vídeo**. A fábrica volta da etapa que falhou.

## 12. Comandos, se preferir o terminal

```bat
python -m fabrica painel
python -m fabrica baixar
python -m fabrica ensaio --id video-001
python -m fabrica aprovar --id video-001 --tipo roteiro --marca "seu nome"
python -m fabrica ensaio --id video-001
python -m fabrica aprovar --id video-001 --tipo video --marca "seu nome"
python -m fabrica status --id video-001
```

## 13. Testes

Os testes automáticos não precisam de placa de vídeo:

```bat
python -m pytest
```

Eles conferem a fila, a trava de repetição, as aprovações e o painel. O vídeo de verdade só sai com os motores locais ligados.
