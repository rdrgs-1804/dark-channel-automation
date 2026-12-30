# Manual da Fábrica Dark

Fábrica local para produzir e publicar vídeos de canal dark no YouTube.

A GPU desta máquina faz o trabalho criativo: roteiro, narração, imagens, animação, montagem, banner, descrição e thumbnail. Nenhum modelo externo entra nessa cadeia. A publicação e a leitura de retenção usam as APIs oficiais do YouTube, autorizadas por você, no seu canal.

Data deste manual: 30 de dezembro de 2026.

## 1. O que a fábrica entrega

Para cada vídeo, a fábrica produz uma pasta pronta. A publicação só acontece depois da sua aprovação do roteiro e do vídeo final.

- roteiro com estrutura escolhida, gancho, batidas e final
- narração em português, com volume padronizado
- vídeo montado, com trilha, efeitos, legendas e capítulos
- título, descrição, tags e marcação de público
- thumbnail própria daquele vídeo
- registro do que foi publicado, com o id do YouTube

Na abertura do canal, a fábrica também produz o pacote de identidade:

- nome e handle sugeridos
- descrição do canal
- palavras-chave
- banner
- avatar
- trailer, quando houver um vídeo já publicado

## 2. O que a lista de referência mostrou

Os canais da lista não são um nicho só. São três ofícios.

**Sobrevivência em boneco palito.** Sobrevivente Palito, 100 Dias Palito, 100 Palito, Teco Palito, Contos de Stick e M.animation. O espectador é o personagem. O título prende a pessoa num lugar, do dia 1 ao dia 100, diante de um apocalipse, um dilúvio, um bunker ou uma ilha. O vídeo é longo, narrado, com capítulos. Contos de Stick se separa do molde porque construiu série, com temporada e personagens. Os canais pequenos da mesma fórmula mostram o resultado de repetir o cenário sem identidade.

**Terror animado em regras.** MANUAL NOTURNO e Não Acenda a Luz. O título já é a regra: uma situação doméstica e uma ordem. Casa, mãe, cachorro, escola, Natal, folclore. O vídeo tem regras numeradas, capítulos e uma pergunta no fim. Os canais grandes desse grupo publicam todo dia. Esta fábrica começa mais devagar, pelo motivo do capítulo 3.

**Relato narrado.** E Se For Real? publica relatos enviados por inscritos, com voz e sensação de caso acontecido. Esse ofício fica fora desta fábrica. História inventada apresentada como relato real quebra a confiança do canal e a regra de conteúdo enganoso.

O endereço `@SobrevivaAnimacao` não abriu. `@Sobreviva` é um canal antigo de bushcraft. Os dois ficaram fora da leitura.

A fábrica nasce para um formato por canal. Misturar palito, regra de terror e relato no mesmo canal apaga a promessa que o inscrito veio buscar.

## 3. Formatos, universo e cadência

Escolha um formato antes de ligar a produção. O primeiro canal começa pelo formato de regras: o vídeo é mais curto e cada etapa fica mais fácil de conferir.

O YouTube não monetiza canal cujo vídeo parece o mesmo molde repetido. A política de conteúdo inautêntico cita, com todas as letras, personagem colocado na mesma situação de novo e de novo com o mesmo resultado, e conteúdo de IA feito com template genérico. Por isso a fábrica não usa uma estrutura única, não publica todo dia no começo e não solta vídeo sem a sua aprovação.

### Universo próprio

Antes do primeiro roteiro, a bíblia descreve um universo fechado:

- 4 a 6 lugares que voltam: a casa, a rua, a escola, a casa da avó, o ponto de ônibus, o sítio
- 4 a 6 personagens que voltam: a mãe, o cachorro, a avó, o vizinho, a professora, o primo
- uma regra do mundo, a mesma em todo vídeo: o que a coisa quer, o que ela imita, o que ela não atravessa
- um objeto-símbolo do canal, o mesmo do avatar

Cada vídeo usa esse universo. O lugar e o personagem podem voltar. A situação, a ameaça e o desfecho mudam. Série com elenco fixo é o exemplo que a própria política de monetização aceita. Molde com o mesmo desfecho é o exemplo que ela recusa.

### Formato A — Regras de terror

- Duração alvo: 10 a 14 minutos
- Voz: segunda pessoa, “você”
- Cadência inicial: 2 ou 3 vídeos por semana
- Visual: ilustração dos lugares do universo, com o mesmo traço
- Título: `Se [situação estranha]… [ORDEM]`
- Thumbnail: um objeto do universo, uma sombra, três a cinco palavras

O vídeo continua sendo uma história de regras. O que muda é o esqueleto. A fábrica sorteia uma destas cinco estruturas e não repete a mesma estrutura em dois vídeos seguidos:

1. **Lista.** Gancho, regras em ordem, caso curto, regra final que reinterpreta a primeira, pergunta.
2. **Contagem regressiva.** A última regra aparece primeiro, incompleta. O vídeo volta e explica cada regra até fechar a que abriu.
3. **Uma noite.** A história anda hora a hora. Cada regra entra quando a noite pede, sem anunciar “regra número”.
4. **Objeto.** Um objeto do universo, o rádio, a foto, a coleira, conduz o vídeo. As regras nascem do que o objeto faz.
5. **Quem voltou.** Um personagem do universo reaparece diferente. As regras servem para descobrir se ainda é ele.

A quantidade de regras também varia: 5, 6, 7 ou 8. Oito regras em todo vídeo é o sinal mais fácil de molde.

### Formato B — Sobrevivência em palito

Filme mais longo. Entra depois que o formato de regras estiver estável, ou como canal separado.

- Duração alvo: 20 a 35 minutos
- Voz: segunda pessoa
- Cadência inicial: 1 ou 2 vídeos por semana
- Estrutura: dia 1, escassez, regra do lugar, virada, dia 100. A virada e o custo do dia 100 mudam de vídeo para vídeo.
- Visual: boneco 2D articulado, animado por código. O cenário pode ser ilustração. O boneco não é redesenhado por modelo de imagem.
- Título: `[Desastre]: [preso onde] do Dia 1 ao Dia 100`
- Thumbnail: o palito pequeno, o lugar grande, o dia marcado

O mesmo boneco, com a mesma bandana ou o mesmo objeto, atravessa os vídeos. O lugar muda. O desfecho não pode ser sempre “sobreviveu por um detalhe no dia 100”.

### Formato que fica de fora

Relato apresentado como fato real, copiado de outro canal ou montado a partir de comentário alheio.

## 4. Regra da IA local

Tudo que interpreta, escreve, desenha, fala ou anima roda nesta máquina.

| Etapa | Onde roda | Sai da máquina? |
| --- | --- | --- |
| Ideia e roteiro | modelo de linguagem local | não |
| Narração | síntese de voz local | não |
| Imagem, banner, avatar, thumbnail | modelo de imagem local | não |
| Boneco palito | animação por código, na CPU | não |
| Clipe curto | modelo de vídeo local, só depois, e só se a placa aguentar | não |
| Legenda | reconhecimento de fala local | não |
| Montagem | FFmpeg local | não |
| Publicação e retenção | APIs do YouTube | sim, só o arquivo, os metadados e a leitura dos números do seu canal |

Baixar o peso de um modelo uma vez, para o disco, faz parte da instalação. Depois disso o prompt, o roteiro e a imagem não são enviados a serviço de IA nenhum.

A publicação precisa de internet porque o YouTube é o destino. Isso não autoriza mandar o roteiro para um modelo na nuvem.

Se um programa da cadeia tentar usar chave de API de IA, a execução para.

## 5. Licença: local não quer dizer monetizável

Rodar o modelo nesta máquina não libera o vídeo para anúncio. Cada peso, cada música e cada efeito precisa de licença que permita uso comercial. A fábrica guarda essa licença num registro e recusa o arquivo que não estiver nele.

Antes de instalar um modelo, abra a licença do peso, não só a do código. As duas podem ser diferentes.

| Peça | Licença conferida em 30/12/2026 | Uso no canal monetizado |
| --- | --- | --- |
| Qwen3 | Apache 2.0 na maior parte dos tamanhos. Confira o cartão do tamanho escolhido. | permitido, se o cartão confirmar |
| Gemma 4 | Apache 2.0 | permitido |
| Gemma 3 e anteriores | Termos Gemma, com política de uso proibido | permitido com essas condições |
| Kokoro-82M | Apache 2.0, código e peso | permitido |
| Qwen3-TTS | Apache 2.0, código e peso | permitido |
| VoxCPM2 | Apache 2.0, código e peso | permitido |
| Z-Image-Turbo | Apache 2.0 | permitido |
| FLUX.2 klein 4B | Apache 2.0 | permitido |
| FLUX.2 klein 9B | licença não comercial da Black Forest Labs | bloqueado, salvo licença comercial comprada |
| FLUX.2 dev e FLUX.1 dev | licença não comercial | bloqueado, salvo licença comercial comprada |
| Wan 2.2 | Apache 2.0 | permitido |
| faster-whisper | uso comercial permitido; o código declara MIT | permitido |
| FFmpeg, Python, SQLite | licenças próprias de cada projeto | permitido |

Música e efeito seguem a mesma regra. Entra na montagem só o arquivo cuja licença autorize uso comercial em vídeo monetizado, com o texto da licença salvo em `licencas/`. Biblioteca “grátis para YouTube” sem texto de licença fica de fora. Trilha gerada por modelo local também entra no registro, com a licença desse modelo.

O registro mínimo de cada item:

```text
nome, versão, origem, licença, uso comercial (sim/não), data da conferência, arquivo da licença
```

Se a licença mudar numa versão nova, a fábrica para até você reconferir. Este capítulo não é parecer jurídico. É a trava para não publicar com peso de uso não comercial.

## 6. Máquina

A fábrica é dimensionada pela memória da placa, não pelo nome dela.

| Memória da GPU | O que cabe com folga | O que fica apertado |
| --- | --- | --- |
| 8 a 12 GB | roteiro quantizado, voz, imagem menor, montagem | vídeo generativo |
| 16 GB | roteiro, voz, Z-Image-Turbo ou FLUX.2 klein 4B, montagem | Wan 2.2 em resolução alta |
| 24 GB | o conjunto acima, com clipe curto de Wan 2.2 em precisão reduzida | filme inteiro gerado quadro a quadro |
| 48 GB ou mais | clipes maiores e menos espera entre um modelo e outro | ainda assim o filme longo sai da montagem |

Disco: reserve espaço para os pesos. Linguagem, imagem, voz e, mais tarde, vídeo passam fácil de algumas dezenas de gigabytes.

A montagem de um filme de regras não depende de gerar 12 minutos de vídeo contínuo. O caminho estável é imagem consistente, movimento leve de câmera, corte e narração. Wan 2.2 fica para depois do primeiro vídeo aprovado, e só em cena de poucos segundos.

O boneco palito não ocupa a GPU. Ele é desenhado e articulado por código.

Enquanto um modelo grande ocupa a placa, o próximo espera. A fila é uma coisa por vez na GPU: primeiro o roteiro, depois a voz, depois as imagens, depois a montagem na CPU.

## 7. Ferramentas

Estas são as opções de partida. A escolha final sai do teste nesta máquina, em português, no seu ouvido e no seu olho.

| Etapa | Opção | Como escolher |
| --- | --- | --- |
| Roteiro | Qwen ou Gemma, via Ollama | três roteiros de cada, lidos em voz alta. Fica o que soa como o canal. |
| Voz | Kokoro, Qwen3-TTS ou VoxCPM2 | o mesmo parágrafo nos três. Fica o sotaque brasileiro que você aguentaria 12 minutos. |
| Imagem | Z-Image-Turbo ou FLUX.2 klein 4B, no ComfyUI | os dois cabem na regra de licença. Z-Image-Turbo é o primeiro teste em placa de 16 GB. |
| Boneco palito | desenho 2D articulado, animado por código | o traço é arquivo do canal, não saída de modelo |
| Vídeo curto | Wan 2.2 | depois do primeiro vídeo aprovado, e só se a placa couber |
| Legenda | faster-whisper | o texto do roteiro corrige a transcrição |
| Montagem | FFmpeg | corte, zoom, mistura, legenda, loudness |
| Registro | Python e SQLite | fila, trava, aprovação, publicação e retenção |

Ollama, ComfyUI e os modelos respondem sem internet depois de instalados. Se algum deles só funcionar chamando serviço externo, ele sai da fábrica.

## 8. Peças da fábrica

```text
bíblia e universo
    -> pauta
    -> roteiro local
    -> trava de repetição
    -> sua aprovação do roteiro
    -> voz local
    -> imagens locais, ou boneco por código
    -> revisão automática das imagens
    -> montagem e volume
    -> thumbnail, título, descrição
    -> sua aprovação do vídeo final
    -> publicação no YouTube
    -> retenção
    -> pauta seguinte
```

Cada etapa grava arquivo e marca o estado no SQLite. Se a máquina cair, a etapa seguinte retoma do último arquivo íntegro.

```text
fabrica/
  biblia/canal.json
  licencas/
  modelos/
  fabrica.sqlite
  fila/
  producao/<id-do-video>/
    roteiro.md
    aprovacao-roteiro.json
    narracao.wav
    cenas/
    revisao-cenas.json
    clipes/
    legendas.srt
    video.mp4
    thumb.jpg
    metadados.json
    aprovacao-video.json
    publicacao.json
  canal/
    banner.png
    avatar.png
    descricao.txt
  registros/
```

## 9. Bíblia do canal

Nada é gerado antes da bíblia existir. Ela é um arquivo local, escrito por você, lido por todas as etapas.

Campos mínimos:

- formato: `regras` ou `palito`
- nome do canal
- idioma: português
- país: Brasil
- público: não é conteúdo infantil
- duração alvo
- cadência: 2 ou 3 por semana no formato de regras, no começo
- voz: modelo, voz escolhida, ritmo, pessoa narrativa
- universo: lugares, personagens, regra do mundo, objeto-símbolo
- traço visual: paleta, época, tipo de casa
- estruturas permitidas
- o que o canal nunca mostra
- horário de publicação
- privacidade padrão: `private` nos testes, horário agendado depois da aprovação
- limiar da trava de repetição

A bíblia também guarda a frase do canal, a que vai para o banner e para o fim da descrição.

## 10. Trava de repetição

A trava compara o vídeo novo com todos os vídeos já aprovados. Ela roda antes da sua leitura do roteiro e de novo antes da publicação.

De cada vídeo aprovado, o SQLite guarda:

- estrutura
- lugar
- personagens
- ameaça
- desfecho
- gancho, as duas primeiras frases
- título
- texto integral do roteiro
- impressão digital do texto

A impressão digital é local: o texto é normalizado, sem acento e sem pontuação, e vira um vetor por um modelo de embedding local, ou, na falta dele, por contagem de trechos de três palavras. A fábrica usa um método só, gravado na bíblia, para a comparação não mudar no meio do canal.

A pauta nova é recusada quando qualquer uma destas regras dispara:

| Regra | Recusa quando |
| --- | --- |
| Trio | lugar, ameaça e desfecho já apareceram juntos |
| Estrutura seguida | a estrutura é a mesma do último vídeo aprovado |
| Estrutura recente | a mesma estrutura já saiu 2 vezes nos últimos 5 vídeos |
| Desfecho seguido | o mesmo tipo de desfecho saiu nos 2 vídeos anteriores |
| Gancho | a similaridade do gancho com qualquer gancho anterior passa de 0,86 |
| Roteiro | a similaridade do roteiro inteiro com qualquer roteiro anterior passa de 0,82 |
| Título | o título normalizado é igual a um título já usado, ou a similaridade passa de 0,90 |

Os limiares 0,86, 0,82 e 0,90 são o ponto de partida. Depois de 10 roteiros aprovados, você ajusta o número na bíblia se a trava estiver deixando passar texto parecido ou barrando texto diferente. O ajuste fica registrado.

Lugar e personagem do universo podem repetir. O que não pode repetir é a combinação que faz dois vídeos contarem a mesma história.

A trava também recusa roteiro que copie frase longa de vídeo publicado por outro canal. A comparação usa só o material que você mesmo salvou como referência de “não copiar”, guardado localmente. A fábrica não baixa vídeo alheio para montar o seu.

## 11. Criação do canal e autorização

A API do YouTube não cria canal. Não existe método para abrir um canal novo, escolher handle ou criar a conta Google. Esse passo é seu, uma vez, no YouTube.

Ordem:

1. Entre na conta Google que vai ser dona do canal.
2. Crie o canal em [youtube.com/create_channel](https://www.youtube.com/create_channel), com o nome e o handle que a fábrica sugeriu e você aprovou.
3. Verifique o canal por telefone. Thumbnail personalizada exige conta verificada.
4. Crie um projeto no Google Cloud. Ative a YouTube Data API v3 e a YouTube Analytics API.
5. Configure o OAuth como está no bloco abaixo.
6. Autorize a fábrica, nesta máquina, com a conta dona do canal. O token fica em arquivo local, fora do repositório.
7. A fábrica confere se o canal autorizado é o canal da bíblia. Se o id não bater, ela não publica.

### O token de 7 dias

Aplicativo OAuth com tipo de usuário Externo e status Testing recebe token de renovação que expira em 7 dias, quando o pedido inclui escopo do YouTube. A publicação automática quebra no oitavo dia.

Há dois jeitos corretos de evitar isso:

- **Modo Personal.** Se o projeto for novo e a conta for só sua, o tipo Personal limita a autorização à conta que criou o aplicativo. Esse modo não tem a expiração de 7 dias e não pede verificação. A escolha é definitiva: projeto Personal não vira Externo depois.
- **Externo, In production.** Se o projeto já estiver como Externo, publique o aplicativo em In production antes da autorização definitiva. Publicar não é o mesmo que verificar. A verificação é outro processo, exigido em outros casos. O aviso de aplicativo não verificado pode continuar aparecendo para você, dono do projeto. O token deixa de expirar em 7 dias.

Token emitido enquanto o aplicativo ainda estava em Testing continua com a data antiga. Depois de mudar o status, autorize de novo e substitua o arquivo do token.

A fábrica testa a renovação no início de cada execução. Se o Google responder que o token não vale mais, ela para e pede nova autorização. Ela não tenta publicar no escuro.

Escopos:

- `https://www.googleapis.com/auth/youtube.upload` para enviar vídeo e thumbnail
- `https://www.googleapis.com/auth/youtube` para banner, descrição do canal e metadados
- `https://www.googleapis.com/auth/yt-analytics.readonly` para ler retenção
- `https://www.googleapis.com/auth/youtube.readonly` porque a consulta de relatórios de Analytics também pede esse escopo

A fábrica pode preparar o pacote antes do canal existir: nomes, descrição, banner e avatar. Aplicar banner e descrição só acontece depois da autorização.

Dois limites da API:

- O título do canal não muda por `channels.update`. A API ignora esse campo. Nome e handle se ajustam no YouTube Studio.
- A foto de perfil não sobe pela API. A fábrica gera o avatar e deixa o arquivo pronto. Você aplica no Studio, em Personalização.

O que a API aplica sozinha, depois do canal criado:

- descrição, até 1.000 caracteres
- palavras-chave, até 500 caracteres
- país e idioma padrão
- banner
- trailer para quem ainda não é inscrito, usando o id de um vídeo já publicado

## 12. Banner, avatar e descrição do canal

Banner, avatar e thumbnail saem do modelo de imagem local, com a bíblia travando paleta e traço. No formato palito, o avatar usa o boneco do canal, exportado pelo mesmo desenho da animação.

### Banner

- Tela: 2560 × 1440, proporção 16:9
- Mínimo aceito pela API: 2048 × 1152
- Arquivo: JPG ou PNG, até 6 MB
- Área segura: o centro, cerca de 1546 × 423 na tela recomendada. Nome do canal e a frase curta ficam dentro dela. O resto é fundo.
- Sem moldura, sombra ou borda desenhada. O YouTube corta o banner de jeitos diferentes no celular, no computador e na TV.

Publicação do banner:

1. `channelBanners.insert` envia a imagem.
2. A fábrica guarda a URL devolvida.
3. `channels.update`, só com a parte de branding, grava descrição, palavras-chave, país e idioma.

`channels.update` substitui os campos de branding que forem enviados. A fábrica lê o canal antes, altera só o que a bíblia define e regrava o conjunto, para não apagar palavra-chave ou país sem querer. Idioma omitido volta para inglês, então o pedido sempre declara `pt`.

### Avatar

- Quadrado, 800 × 800 ou maior
- O mesmo símbolo em todas as thumbnails, pequeno, num canto
- Arquivo gerado em `canal/avatar.png`
- Aplicação manual no Studio

### Descrição do canal

A descrição responde três coisas, nesta ordem: o que o vídeo faz com quem assiste, com que frequência sai vídeo novo, e que as histórias são ficção.

No começo, a frequência escrita na descrição é a cadência real, 2 ou 3 vídeos por semana. Prometer vídeo toda noite e publicar três vezes por semana quebra a frase do canal.

Modelo para o formato de regras:

```text
Uma coisa estranha acontece na sua casa. Estas são as regras para chegar vivo até de manhã.

Histórias de terror animadas, narradas como instrução. Vídeo novo algumas vezes por semana.

Todas as histórias deste canal são ficção.
```

Modelo para o formato palito:

```text
Você acorda no dia 1. O lado de fora já não é o mesmo.

Histórias de sobrevivência em animação, do primeiro dia ao centésimo.

Todas as histórias deste canal são ficção.
```

## 13. Pauta e roteiro

A pauta nasce da bíblia, do universo, da trava e, quando já houver número, da retenção dos vídeos anteriores. O modelo local devolve três ideias. A trava derruba as que repetem. Você escolhe uma.

O roteiro declara, no topo, a estrutura, o lugar, os personagens, a ameaça, o desfecho e o gancho. Sem esses campos a trava não roda.

O roteiro sai com duração estimada pela contagem de palavras da narração. Se passar da faixa da bíblia, volta para o modelo local cortar ou alongar antes de qualquer imagem ser gerada.

Nenhuma imagem é gerada antes da sua aprovação do roteiro. A aprovação fica em `aprovacao-roteiro.json`, com data e a sua marca. Sem esse arquivo, a fila não avança.

## 14. Voz, imagem e animação

A voz é local, sempre a mesma da bíblia. Trocar de voz no meio do canal quebra o reconhecimento. O arquivo mestre é WAV. A montagem usa esse WAV como relógio: cada cena dura o trecho narrado, com uma folga curta.

A narração sai bloco por bloco, um bloco por cena. Bloco com pronúncia grave é gerado de novo sozinho. O vídeo inteiro não precisa ser refeito por causa de uma palavra.

### Formato de regras

As imagens seguem a ficha do universo: traço, paleta, roupa de cada personagem, hora do dia. Cada cena vira um pedido de imagem. Um vídeo de 10 a 14 minutos usa cerca de 100 a 140 imagens, contando thumbnail e variações recusadas na revisão. Lugar já aprovado pode voltar como fundo, com mudança de hora, objeto e enquadramento. Personagem que volta usa a mesma ficha.

### Formato palito

O boneco é um arquivo 2D do canal: cabeça, tronco, braços, pernas, articulações e o objeto-símbolo. Um programa local posa esse boneco quadro a quadro, em cima do cenário. Andar, apontar, olhar para a porta e segurar a lanterna são movimentos do rig, não um desenho novo.

O modelo de imagem pode fazer o cenário, o objeto e a thumbnail. Ele não redesenha o boneco. Assim o traço não muda de cena para cena, e a GPU fica livre para cenário e voz.

### Clipe generativo

Wan 2.2 entra só depois do primeiro vídeo aprovado, em cena curta, quando a placa aguentar. Clipe que troca rosto, mão ou cômodo é descartado. A cena volta para imagem parada com movimento de câmera.

## 15. Revisão automática das imagens

Cada imagem passa por uma revisão local antes da montagem. A revisão não substitui o seu olho no vídeo final. Ela impede que a montagem comece com cena quebrada.

A revisão confere:

- proporção e resolução pedidas
- o lugar da cena, comparado com a ficha do universo
- o personagem da cena, comparado com a ficha e com uma imagem-mãe aprovada
- mão, braço e perna a mais ou a menos, quando a cena mostra pessoa
- texto deformado dentro da imagem. Letra de thumbnail e de placa é desenhada depois, com fonte local, nunca pelo modelo de imagem.
- imagem quase igual à cena anterior, quando o roteiro pedia cena nova

No formato palito, a revisão do boneco é geométrica: o arquivo do rig está completo, a pose não atravessa o corpo, o objeto-símbolo está na mão certa.

Imagem reprovada é gerada de novo, até 3 vezes. Na terceira falha, a cena para e espera você. A fábrica não monta o vídeo com cena reprovada.

O resultado de cada cena fica em `revisao-cenas.json`.

## 16. Montagem e volume

A montagem é local, com FFmpeg.

Entram:

- narração
- imagens, poses do boneco e clipes na ordem do roteiro
- movimento leve de câmera nas imagens paradas
- trilha baixa, para a voz continuar inteligível
- efeito pontual, porta, chuva, rádio, sem cobrir a fala
- legenda, com o texto do roteiro corrigindo o que o faster-whisper ouviu
- capítulos no arquivo de metadados

Saída padrão do vídeo longo: 1920 × 1080, 16:9, áudio estéreo, 48 kHz.

O volume do vídeo pronto segue um alvo único, para um vídeo não sair muito mais alto que o outro:

- voz na frente
- trilha cerca de 18 a 22 dB abaixo da voz enquanto houver fala
- loudness integrada do arquivo final em -14 LUFS
- pico verdadeiro em -1 dBTP ou abaixo

O YouTube não publica -14 LUFS como regra de envio. Esse número é o alvo de trabalho desta fábrica, porque o próprio player costuma abaixar vídeo mais alto e não levanta vídeo mais baixo. A fábrica mede o arquivo com o medidor de loudness do FFmpeg e grava o resultado em `metadados.json`. Fora da faixa de -15 a -13 LUFS, ou com pico acima de -1 dBTP, o vídeo não segue para aprovação.

A fábrica também mede:

- a duração bate com a narração
- não há trecho mudo longo no meio da fala
- o primeiro segundo já mostra imagem
- a legenda não estoura a borda

## 17. Título, descrição e thumbnail de cada vídeo

Todo vídeo publicado leva thumbnail própria. A fábrica não reaproveita a thumbnail do vídeo anterior.

### Thumbnail

- Proporção 16:9
- Tela de trabalho: 3840 × 2160, que é a recomendação atual do YouTube. 1920 × 1080 também serve, desde que a largura passe de 640.
- JPG ou PNG
- Pela API, o arquivo pode ter até 50 MB. A fábrica exporta bem abaixo disso.
- Poucas palavras, legíveis no celular
- O mesmo símbolo do avatar
- Conta verificada, senão o YouTube recusa a thumbnail personalizada

A thumbnail nasce depois do roteiro aprovado, a partir da cena mais clara da história. O texto é desenhado com fonte local.

### Título

Até 100 caracteres. O título repete a promessa da bíblia e muda a situação. A trava do capítulo 10 vale para o título.

### Descrição

A descrição do vídeo traz:

- duas ou três linhas da história, sem entregar o final
- capítulos com tempo
- a pergunta do fim
- a frase de ficção
- o aviso de que o canal usa animação

Os capítulos mudam com a estrutura. Um vídeo em contagem regressiva não pode receber os mesmos carimbos de um vídeo em lista.

### Tags e categoria

Tags curtas, do próprio roteiro. Categoria coerente com animação e entretenimento. Público: o vídeo declara que não é conteúdo infantil.

## 18. Aprovação e publicação

A publicação usa a YouTube Data API v3. Upload, thumbnail e banner só rodam com o consentimento gravado e com o token ainda válido.

### Duas aprovações

1. Você aprova o roteiro. Sem isso, voz e imagem não começam.
2. Você assiste ao vídeo final e aprova. Sem isso, o YouTube não recebe o arquivo.

A aprovação do vídeo cobre imagem, voz, volume, thumbnail, título, descrição e capítulos. Reprovar devolve a pasta para a etapa apontada, sem apagar o que já passou.

### O que sobe depois da aprovação

1. A fábrica confere se esse id de produção já tem vídeo no YouTube. Se tiver, ela não envia de novo.
2. `videos.insert` envia o MP4 em envio retomável e grava o endereço da sessão em `publicacao.json` antes de mandar o arquivo.
3. Se a internet cair, a próxima execução retoma a mesma sessão. Ela não abre um envio novo.
4. Se a sessão se perder e o id do YouTube ainda não existir, a fábrica lista os envios recentes do canal e procura o mesmo título e a mesma duração. Achou, grava esse id e segue para a thumbnail. Não achou, aí sim envia.
5. A fábrica espera o processamento.
6. `thumbnails.set` aplica a thumbnail daquele vídeo.
7. Se a bíblia usar playlist, o vídeo entra na playlist.
8. `publicacao.json` grava o id, o horário e a privacidade. O estado no SQLite passa a `publicado`.

A privacidade nunca fica implícita. Pedido sem privacidade pode nascer público. A fábrica sempre envia o valor da bíblia.

Para publicar mais tarde, o vídeo sobe como privado com horário de publicação, e só depois da sua aprovação. O YouTube torna o vídeo público nesse horário.

Projetos de API ainda não verificados podem enviar vídeo público ou não listado. A verificação da API continua necessária quando a cota padrão não bastar. A cota padrão de envio é 100 vídeos por dia, em faixa própria. Thumbnail custa 50 unidades. Banner custa 50. Descrição do canal custa 50. Dois ou três vídeos por semana cabem nessa cota com folga.

### Modos

**Ensaio.** A fábrica gera a pasta completa e não chama o YouTube.

**Privado.** Depois da sua aprovação, envia como privado, com thumbnail, para você conferir no Studio.

**Agendado.** Depois da sua aprovação, envia privado com horário. Esse é o modo de operação.

Não existe modo que publique vídeo ainda não aprovado.

### Quando a esteira está estável

A esteira só é considerada estável depois de 10 vídeos seguidos aprovados por você, no roteiro e no vídeo final, sem reprovação no meio. Reprovação zera a contagem.

Esses 10 vídeos podem ser de ensaio ou privados. Estabilidade não liga publicação sozinha. Ela só diz que a fábrica pode preparar a semana inteira e deixar os vídeos prontos para a sua aprovação.

Mesmo com a esteira estável, a fábrica para se:

- a trava de repetição disparar
- o arquivo de vídeo estiver incompleto
- a thumbnail não existir
- o volume estiver fora do alvo
- alguma imagem continuar reprovada
- o canal autorizado não for o da bíblia
- a declaração de público infantil estiver vazia
- o token não renovar
- a licença de algum arquivo usado não estiver no registro

## 19. Retenção e pauta

Depois que o vídeo está no ar, a fábrica lê os números pela YouTube Analytics API. Isso não usa modelo externo. É consulta autorizada ao seu canal.

A retenção de um vídeo sai de `reports.query`, um vídeo por consulta:

```text
ids=channel==MINE
dimensions=elapsedVideoTimeRatio
metrics=audienceWatchRatio,relativeRetentionPerformance
filters=video==ID_DO_VIDEO
```

`audienceWatchRatio` diz quanto da audiência ainda está no vídeo em cada ponto. `relativeRetentionPerformance` compara esse ponto com vídeos de duração parecida.

A consulta também traz, por vídeo, visualizações, duração média assistida e porcentagem média assistida. Impressão de thumbnail e taxa de clique, quando a API da conta liberar esse relatório, entram no mesmo registro. Se o relatório de alcance não vier, a pauta segue com retenção e duração média.

Regras de uso:

- A leitura espera o vídeo completar 7 dias no ar. Antes disso o número oscila demais para mudar a bíblia.
- A fábrica cruza a queda de retenção com os capítulos. Queda logo depois do gancho aponta gancho fraco. Queda sempre no mesmo tipo de bloco aponta estrutura cansada.
- A pauta seguinte prefere lugar, estrutura e tipo de gancho cuja retenção aos 30% do vídeo ficou acima da mediana dos últimos 8 vídeos.
- Um vídeo fora da curva não muda a bíblia sozinho. A mudança pede o mesmo sinal em pelo menos 3 vídeos.
- Toda mudança de bíblia sugerida pelos números espera a sua aprovação. A fábrica não reescreve o universo sozinha.

Os números ficam no SQLite, ligados ao id do YouTube e à ficha do roteiro. Sem essa ligação, a retenção não ensina nada à pauta.

## 20. Declaração de IA e regras do canal

Animação claramente irreal, como boneco palito ou desenho de terror, em geral não exige o rótulo de conteúdo sintético realista. Cena que pareça filmagem real de pessoa, lugar ou acontecimento exige. Nesse caso a fábrica marca `status.containsSyntheticMedia` como verdadeiro no envio.

A descrição do canal e a de cada vídeo dizem que a história é ficção.

A fábrica não:

- copia roteiro, thumbnail ou vídeo de outro canal
- publica relato inventado como caso real
- compra view, like ou comentário
- dispara comentário automático
- usa a API para qualquer ação que você não autorizou
- publica arquivo cuja licença não permita uso comercial

## 21. Passo a passo da primeira montagem

Comece pelo formato de regras.

| Passo | Fazer | Pronto quando |
| --- | --- | --- |
| 1 | Ver a GPU no painel ou no sistema, NVIDIA, Intel ou AMD, e o espaço em disco | você sabe o que cabe na placa |
| 2 | Instalar Python, FFmpeg, Ollama e ComfyUI | cada um responde sem internet |
| 3 | Conferir a licença de cada modelo, voz, música e efeito e gravar o registro | nenhum item de uso não comercial entrou |
| 4 | Escrever a bíblia e o universo em `canal.json` | nome, voz, lugares, personagens, estruturas e proibições definidos |
| 5 | Gerar pauta e roteiro, com a trava ligada | 3 roteiros que você aprovaria, com estruturas diferentes |
| 6 | Gerar a narração, bloco por bloco | cerca de 12 minutos sem erro grave de pronúncia |
| 7 | Gerar as imagens e rodar a revisão automática | traço e personagem consistentes, cenas reprovadas refeitas |
| 8 | Montar com zoom, corte, trilha, legenda e volume | um `video.mp4` que você assiste até o fim, dentro do alvo de loudness |
| 9 | Gerar thumbnail, título, descrição e capítulos | thumbnail legível no celular |
| 10 | Juntar tudo num comando que retoma de onde parou | a pasta sai do zero sem você trocar de etapa na mão |
| 11 | Criar o canal, verificar o telefone, configurar OAuth em Personal ou In production | a fábrica confirma o id do canal e renova o token |
| 12 | Aprovar e enviar como privado | thumbnail e capítulos corretos no Studio |
| 13 | Agendar as publicações seguintes, cada uma depois da sua aprovação | 10 vídeos aprovados seguidos |
| 14 | Ler a retenção aos 7 dias e ajustar a bíblia, com a sua aprovação | a pauta usa esses dados |

## 22. Rotina da semana

Com cadência de 2 ou 3 vídeos:

1. A fábrica lê a bíblia, o registro e a retenção dos vídeos com 7 dias ou mais.
2. Propõe pautas inéditas, já filtradas pela trava.
3. Escreve o roteiro na GPU.
4. Espera a sua aprovação do roteiro.
5. Gera voz, imagens, revisão, montagem, thumbnail e textos.
6. Espera a sua aprovação do vídeo final.
7. Envia como privado, com horário, e grava o id.
8. Acrescenta a ficha do vídeo à trava.

Se qualquer passo falhar, aquele vídeo não sobe. Vídeo pela metade não entra na fila de publicação. Os outros vídeos da semana seguem.

## 23. Conferência antes de considerar um vídeo pronto

- O formato e a estrutura são os declarados no roteiro.
- A estrutura não repete a do vídeo anterior.
- A trava passou, com lugar, ameaça, desfecho, gancho e texto.
- A premissa usa o universo do canal.
- A voz é a voz do canal.
- O personagem e o lugar se mantêm.
- A revisão automática não deixou cena reprovada.
- O volume está no alvo.
- A thumbnail é nova e legível no celular.
- Título, descrição e capítulos falam do mesmo vídeo.
- A descrição diz que é ficção.
- O público está declarado.
- As licenças dos arquivos usados estão no registro.
- O roteiro e o vídeo final têm a sua aprovação.
- No envio privado ou agendado, o id do YouTube ficou gravado uma única vez.

## 24. O que este manual deixa para a construção

O código ainda não está neste repositório. O capítulo 21 é a montagem da operação, depois que o programa existir. O capítulo 25 é a implementação desse programa, módulo por módulo.

A primeira versão útil é o modo ensaio do formato de regras, com um vídeo completo saindo da GPU local e passando pelas duas aprovações. O envio ao YouTube entra depois que esse vídeo existir, o canal estiver autorizado e o token não estiver no prazo de 7 dias.

## 25. Passo a passo da implementação

Este capítulo é a ordem de escrever o código. Cada etapa só começa quando a anterior estiver pronta. O formato da primeira versão é regras. Palito, Wan 2.2 e retenção entram depois do primeiro vídeo de ensaio aprovado.

A linguagem é Python. O registro é SQLite. A montagem chama o FFmpeg. Os modelos são processos locais: Ollama para o roteiro, o motor de voz escolhido, ComfyUI para a imagem, faster-whisper para a legenda.

### 25.1 Regras que o código obedece desde o primeiro arquivo

- Um comando, `python -m fabrica`, recebe a etapa e o id do vídeo.
- Cada etapa lê o estado no SQLite, grava arquivo na pasta do vídeo e só então marca a etapa como concluída.
- Etapa já concluída, com arquivo íntegro, não roda de novo. É assim que a execução retoma depois de queda.
- A GPU atende uma etapa por vez. Um arquivo de trava impede duas gerações ao mesmo tempo.
- Nenhuma chamada sai para API de IA. O teste dessa regra procura chave e endereço de serviço externo na configuração e aborta se achar.
- Modelo, música ou efeito sem licença comercial no registro não entra na pasta do vídeo.
- Voz e imagem só começam com `aprovacao-roteiro.json`. O YouTube só é chamado com `aprovacao-video.json`.
- O modo ensaio nunca importa o cliente do YouTube.

### 25.2 Árvore do código

```text
fabrica/
  __main__.py          comando
  config.py            caminhos, modo, trava de rede de IA
  db.py                SQLite
  licencas.py          registro e recusa
  biblia.py            leitura e validação de canal.json
  fila.py              estado do vídeo e retomada
  gpu.py               uma geração por vez
  pauta.py             ideias
  roteiro.py           roteiro local
  trava.py             repetição
  aprovacao.py         as duas aprovações
  voz.py               narração por bloco
  imagem.py            cenas no ComfyUI
  revisao.py           revisão automática
  montagem.py          FFmpeg, legenda, loudness
  pacote.py            título, descrição, capítulos, thumbnail
  canal.py             banner, avatar, descrição
  youtube.py           OAuth, envio, thumbnail, banner
  retencao.py          Analytics
  palito.py            rig 2D, só na segunda fase
tests/
  fixtures/            bíblia curta, roteiro, wav, imagem
```

Os dados de trabalho continuam nas pastas do capítulo 8. O código não grava token, peso de modelo nem vídeo dentro do repositório.

### 25.3 Banco

Uma tabela `videos` guarda id, estado, estrutura, lugar, ameaça, desfecho, gancho, título, caminhos e datas das duas aprovações.

Uma tabela `publicacoes` guarda id do vídeo, id do YouTube, sessão de envio retomável, privacidade e horário.

Uma tabela `retencao` guarda id do YouTube, data da leitura e os pontos de `audienceWatchRatio`.

Uma tabela `licencas` guarda o registro do capítulo 5.

Estados do vídeo, nesta ordem:

```text
rascunho
roteiro_pronto
roteiro_aprovado
voz_pronta
cenas_prontas
revisao_ok
montado
pacote_pronto
video_aprovado
enviando
publicado
falhou
```

`falhou` guarda a etapa e o motivo. A retomada volta para a etapa que falhou, sem apagar arquivo aprovado.

### 25.4 Etapas de código

| Etapa | Implementar | Pronto quando |
| --- | --- | --- |
| 1 | `config.py`, pastas, `.gitignore` para token, modelos e produção | o comando sobe e recusa configuração com chave de IA externa |
| 2 | `db.py` e os estados | um vídeo de teste nasce em `rascunho` e muda de estado |
| 3 | `licencas.py` | arquivo sem licença comercial é recusado, com o motivo gravado |
| 4 | `biblia.py` | `canal.json` incompleto não passa; bíblia completa carrega universo, estruturas e limiares |
| 5 | `gpu.py` e `fila.py` | a segunda geração espera a primeira; queda no meio retoma a mesma etapa |
| 6 | `pauta.py` e `roteiro.py` falando com o Ollama local | sai `roteiro.md` com estrutura, lugar, personagens, ameaça, desfecho e gancho no topo |
| 7 | `trava.py` | as regras do capítulo 10 recusam trio repetido, estrutura seguida, gancho, roteiro e título parecidos |
| 8 | `aprovacao.py` | sem a sua marca, a fila não sai de `roteiro_pronto` |
| 9 | `voz.py` | cada bloco vira WAV; bloco refeito não apaga os outros; a narração junta na ordem |
| 10 | `imagem.py` | cada cena vira imagem local; lugar e personagem usam a ficha da bíblia |
| 11 | `revisao.py` | cena fora de proporção, personagem trocado ou texto deformado é gerada de novo até 3 vezes e depois para |
| 12 | `montagem.py` | sai `video.mp4` em 1920 × 1080, com legenda, e loudness entre -15 e -13 LUFS, pico até -1 dBTP |
| 13 | `pacote.py` | saem título, descrição, capítulos da estrutura usada e `thumb.jpg` com texto em fonte local |
| 14 | comando único de ensaio | um vídeo sai do zero até `pacote_pronto`, e uma segunda execução não refaz etapa já concluída |
| 15 | `canal.py` | saem banner 2560 × 1440, avatar e descrição; nada é enviado ainda |
| 16 | `youtube.py`, só OAuth e leitura do canal | a fábrica renova o token e confirma o id do canal da bíblia |
| 17 | envio privado, retomável | queda de rede retoma a mesma sessão; segunda execução não cria outro vídeo |
| 18 | thumbnail, banner e descrição pela API | o Studio mostra a thumbnail e os capítulos do vídeo privado |
| 19 | agendamento | vídeo aprovado sobe privado com horário; vídeo sem aprovação não sobe |
| 20 | `retencao.py` | vídeo com 7 dias grava a curva e a pauta seguinte lê essa curva |

As etapas 1 a 14 são a primeira versão. As etapas 15 a 20 só começam depois de um vídeo de ensaio aprovado por você.

### 25.5 Como testar sem depender da placa

As etapas 1 a 5, 7, 8 e a proteção de envio rodam com arquivo de mentira, sem modelo.

- Trava: dois roteiros iguais são recusados; dois roteiros diferentes, no mesmo lugar do universo, passam.
- Aprovação: apagar `aprovacao-roteiro.json` impede a voz.
- Retomada: apagar só o WAV do bloco 3 refaz o bloco 3 e mantém os outros.
- Loudness: um WAV alto demais é corrigido ou barrado.
- Envio: com o cliente do YouTube substituído por um dublê, a segunda chamada não envia de novo quando `publicacao.json` já tem id.

As etapas 6, 9, 10 e 12 precisam da máquina real. O critério delas é o arquivo que você consegue ler, ouvir ou assistir, não só o teste automático.

### 25.6 O que fica para a segunda fase

Depois dos 10 vídeos aprovados seguidos do formato de regras:

1. `palito.py`: rig 2D, poses e composição sobre o cenário. A revisão passa a ser geométrica, como no capítulo 15.
2. Clipe curto com Wan 2.2, atrás de uma chave na bíblia, desligada por padrão.
3. Ajuste dos limiares da trava, com o registro do capítulo 10.

Nada disso entra na primeira versão. A primeira versão termina quando um vídeo de regras, em modo ensaio, chega a `pacote_pronto` e você aprova o roteiro e o vídeo.
