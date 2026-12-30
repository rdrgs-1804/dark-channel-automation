# Manual da Fábrica Dark

Fábrica local para produzir e publicar vídeos de canal dark no YouTube.

A GPU desta máquina faz o trabalho criativo: roteiro, narração, imagens, animação, montagem, banner, descrição e thumbnail. Nenhum modelo externo entra nessa cadeia. A única saída de rede da publicação é a API oficial do YouTube, autorizada por você, no seu canal.

Data deste manual: 30 de dezembro de 2026.

## 1. O que a fábrica entrega

Para cada vídeo aprovado, a fábrica produz uma pasta pronta e, no modo automático, publica:

- roteiro com gancho, batidas, regras ou dias, e final
- narração em português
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

**Terror animado em regras.** MANUAL NOTURNO e Não Acenda a Luz. O título já é a regra: uma situação doméstica e uma ordem. Casa, mãe, cachorro, escola, Natal, folclore. O vídeo tem regras numeradas, capítulos e uma pergunta no fim. A cadência dos canais grandes desse grupo é diária.

**Relato narrado.** E Se For Real? publica relatos enviados por inscritos, com voz e sensação de caso acontecido. Esse ofício fica fora desta fábrica. História inventada apresentada como relato real quebra a confiança do canal e a regra de conteúdo enganoso.

O endereço `@SobrevivaAnimacao` não abriu. `@Sobreviva` é um canal antigo de bushcraft. Os dois ficaram fora da leitura.

A fábrica nasce para um formato por canal. Misturar palito, regra de terror e relato no mesmo canal apaga a promessa que o inscrito veio buscar.

## 3. Formatos que a fábrica pode assumir

Escolha um antes de ligar a produção.

### Formato A — Regras de terror

Melhor ponto de partida para cadência diária.

- Duração alvo: 10 a 14 minutos
- Voz: segunda pessoa, “você”
- Estrutura: gancho, 8 regras, um caso curto no meio, explicação, regra final, pergunta
- Visual: animação ilustrada, casa, rua, escola, interior
- Título: `Se [situação estranha]… [ORDEM]`
- Thumbnail: um objeto doméstico, uma sombra, três a cinco palavras

### Formato B — Sobrevivência em palito

Filme mais longo. Pede série para o canal não virar troca de cenário.

- Duração alvo: 20 a 35 minutos
- Voz: segunda pessoa
- Estrutura: dia 1, escassez, regra do lugar, virada, dia 100
- Visual: o mesmo boneco, o mesmo traço, o mesmo lugar do começo ao fim
- Título: `[Desastre]: [preso onde] do Dia 1 ao Dia 100`
- Thumbnail: o palito pequeno, o lugar grande, o dia marcado

### Formato que fica de fora

Relato apresentado como fato real, copiado de outro canal ou montado a partir de comentário alheio.

## 4. Regra da IA local

Tudo que interpreta, escreve, desenha, fala ou anima roda nesta máquina.

| Etapa | Onde roda | Sai da máquina? |
| --- | --- | --- |
| Ideia e roteiro | modelo de linguagem local | não |
| Narração | síntese de voz local | não |
| Imagem, banner, avatar, thumbnail | modelo de imagem local | não |
| Animação curta | modelo de vídeo local, quando a placa aguentar | não |
| Legenda | reconhecimento de fala local | não |
| Montagem | FFmpeg local | não |
| Publicação | API do YouTube | sim, só o arquivo e os metadados do seu canal |

Baixar o peso de um modelo uma vez, para o disco, faz parte da instalação. Depois disso o prompt, o roteiro e a imagem não são enviados a serviço de IA nenhum.

A publicação precisa de internet porque o YouTube é o destino. Isso não autoriza mandar o roteiro para um modelo na nuvem.

Se um programa da cadeia tentar usar chave de API de IA, a execução para.

## 5. Máquina

A fábrica é dimensionada pela memória da placa, não pelo nome dela.

| Memória da GPU | O que cabe com folga | O que fica apertado |
| --- | --- | --- |
| 8 a 12 GB | roteiro quantizado, voz, imagem menor, montagem | vídeo generativo longo |
| 16 GB | roteiro, voz, imagem em resolução de thumbnail, clipes curtos | vídeo 720p com modelo grande |
| 24 GB | o conjunto acima, com modelo de vídeo em precisão reduzida e clipes de poucos segundos | filme inteiro gerado quadro a quadro |
| 48 GB ou mais | clipes maiores e menos espera entre um modelo e outro | ainda assim o filme longo sai da montagem, não de um único passe de vídeo |

Disco: reserve espaço para os pesos. Um conjunto de linguagem, imagem, voz e vídeo passa fácil de algumas dezenas de gigabytes.

A montagem de um filme de regras não depende de gerar 12 minutos de vídeo contínuo. O caminho estável é imagem consistente, movimento curto, corte e narração. O modelo de vídeo entra em cenas de poucos segundos.

Enquanto um modelo grande ocupa a placa, o próximo espera. A fila é uma coisa por vez na GPU: primeiro o roteiro, depois a voz, depois as imagens, depois os clipes, depois a montagem na CPU.

## 6. Peças da fábrica

```text
bíblia do canal
    -> pauta
    -> roteiro local
    -> trava de repetição
    -> voz local
    -> imagens locais
    -> clipes locais
    -> montagem
    -> thumbnail, título, descrição
    -> pasta do vídeo
    -> publicação no YouTube
    -> registro
```

Cada etapa grava arquivo. Se a máquina cair, a etapa seguinte retoma do último arquivo íntegro.

Pastas de trabalho:

```text
fabrica/
  biblia/canal.json
  modelos/                  pesos locais
  fila/
  producao/<id-do-video>/
    roteiro.md
    narracao.wav
    cenas/
    clipes/
    legendas.srt
    video.mp4
    thumb.jpg
    metadados.json
    publicacao.json
  canal/
    banner.png
    avatar.png
    descricao.txt
  registros/
```

## 7. Bíblia do canal

Nada é gerado antes da bíblia existir. Ela é um arquivo local, escrito por você, lido por todas as etapas.

Campos mínimos:

- formato: `regras` ou `palito`
- nome do canal
- idioma: português
- país: Brasil
- público: não é conteúdo infantil
- duração alvo
- voz: timbre, ritmo, pessoa narrativa
- traço visual: paleta, época, tipo de casa ou de boneco
- o que o canal nunca mostra
- horário de publicação
- privacidade padrão: `private` nos testes, `public` ou horário agendado na operação
- lista de premissas já usadas

A bíblia também guarda a frase do canal, a que vai para o banner e para o fim da descrição.

## 8. Criação do canal

A API do YouTube não cria canal. Não existe método para abrir um canal novo, escolher handle ou criar a conta Google. Esse passo é seu, uma vez, no YouTube.

Ordem:

1. Entre na conta Google que vai ser dona do canal.
2. Crie o canal em [youtube.com/create_channel](https://www.youtube.com/create_channel), com o nome e o handle que a fábrica sugeriu e você aprovou.
3. Verifique o canal por telefone. Thumbnail personalizada exige conta verificada.
4. Crie um projeto no Google Cloud, ative a YouTube Data API v3 e gere a credencial OAuth de aplicativo instalado.
5. Autorize a fábrica, nesta máquina, com essa conta. O token fica em arquivo local, fora do repositório.
6. A fábrica confere se o canal autorizado é o canal da bíblia. Se o id não bater, ela não publica.

A fábrica pode preparar o pacote antes do canal existir: nomes, descrição, banner e avatar. Aplicar banner e descrição só acontece depois da autorização.

Dois limites da API, para não procurar o que ela não faz:

- O título do canal não muda por `channels.update`. A API ignora esse campo. Nome e handle se ajustam no YouTube Studio.
- A foto de perfil não sobe pela API. A fábrica gera o avatar e deixa o arquivo pronto. Você aplica no Studio, em Personalização.

O que a API aplica sozinha, depois do canal criado:

- descrição, até 1.000 caracteres
- palavras-chave, até 500 caracteres
- país e idioma padrão
- banner
- trailer para quem ainda não é inscrito, usando o id de um vídeo já publicado

## 9. Banner, avatar e descrição do canal

A identidade visual sai do mesmo modelo de imagem local que faz as thumbnails, com a bíblia travando paleta e traço.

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

Modelo para o formato de regras:

```text
Uma coisa estranha acontece na sua casa. Estas são as regras para chegar vivo até de manhã.

Histórias de terror animadas, narradas como instrução. Vídeo novo toda noite.

Todas as histórias deste canal são ficção.
```

Modelo para o formato palito:

```text
Você acorda no dia 1. O lado de fora já não é o mesmo.

Histórias de sobrevivência em animação, do primeiro dia ao centésimo.

Todas as histórias deste canal são ficção.
```

## 10. Pauta e roteiro

A pauta nasce da bíblia e da lista de premissas já usadas. O modelo local recebe essa lista e devolve três ideias. A trava recusa ideia cujo lugar, ameaça e desfecho já apareceram juntos.

### Roteiro de regras

1. Gancho nos primeiros 20 segundos: a situação e a primeira ordem.
2. Oito regras, cada uma com um número e um verbo.
3. Entre as regras, o que acontece com quem desobedece, sem repetir a mesma morte.
4. Um caso curto, com cidade brasileira e nome comum, apresentado como exemplo da história, nunca como notícia.
5. A regra final, que reinterpreta a primeira.
6. Pergunta para comentário.
7. Frase de ficção.

### Roteiro de palito

1. Dia 1: o lugar e o que acabou.
2. Contagem do que existe: água, comida, saída, barulho.
3. Uma regra prática do lugar.
4. Virada no meio: o abrigo falha ou alguém chega.
5. Dia 100: o custo de ter ficado.
6. Capítulos por bloco de dias, não um capítulo por dia se o vídeo passar de 40 marcas.

O roteiro sai com duração estimada pela contagem de palavras da narração. Se passar da faixa da bíblia, volta para o modelo local cortar ou alongar antes de qualquer imagem ser gerada.

## 11. Voz, imagem e animação

A voz é local, sempre a mesma da bíblia. Trocar de voz no meio do canal quebra o reconhecimento. O arquivo mestre é WAV. A montagem usa esse WAV como relógio: cada cena dura o trecho narrado, com uma folga curta.

As imagens seguem uma ficha fixa por canal: traço, lente, paleta, roupa do personagem, hora do dia. Cada cena do roteiro vira um pedido de imagem. A fábrica gera a imagem, confere proporção e segue.

Animação:

- Cena parada com movimento leve de câmera resolve a maior parte do vídeo de regras.
- Clipe generativo local entra quando a cena pede ação: a porta, a mão, o vulto no corredor.
- Clipe longo demais é cortado. Continuidade de rosto e de cômodo vale mais do que movimento.

No formato palito, o boneco é um ativo do canal, redesenhado a partir da mesma referência em toda cena. Se o traço mudar, a cena é gerada de novo.

## 12. Montagem

A montagem é local, com FFmpeg.

Entram:

- narração
- imagens e clipes na ordem do roteiro
- trilha baixa, para a voz continuar inteligível
- efeito pontual, porta, chuva, rádio, sem cobrir a fala
- legenda queimada ou arquivo de legenda, conforme a bíblia
- capítulos no arquivo de metadados

Saída padrão do vídeo longo: 1920 × 1080, 16:9, áudio estéreo.

A fábrica mede o vídeo pronto:

- a duração bate com a narração
- não há trecho mudo longo no meio da fala
- o primeiro segundo já mostra imagem
- a legenda não estoura a borda

Se uma medida falhar, o vídeo não entra na fila de publicação.

## 13. Título, descrição e thumbnail de cada vídeo

Todo vídeo publicado leva thumbnail própria. A fábrica não reaproveita a thumbnail do vídeo anterior.

### Thumbnail

- Proporção 16:9
- Tela de trabalho: 3840 × 2160, que é a recomendação atual do YouTube. 1920 × 1080 também serve, desde que a largura passe de 640.
- JPG ou PNG
- Pela API, o arquivo pode ter até 50 MB. A fábrica exporta bem abaixo disso.
- Poucas palavras, legíveis no celular
- O mesmo símbolo do avatar
- Conta verificada, senão o YouTube recusa a thumbnail personalizada

A thumbnail é gerada depois do roteiro aprovado, a partir da cena mais clara da história. O texto da thumbnail é desenhado na montagem da imagem, com fonte local, para a letra não sair deformada pelo modelo de imagem.

### Título

Até 100 caracteres. O título repete a promessa da bíblia e muda a situação. A fábrica recusa título igual a outro já publicado.

### Descrição

A descrição do vídeo traz:

- duas ou três linhas da história, sem entregar a regra final
- capítulos com tempo
- a pergunta do fim
- a frase de ficção
- o aviso de que o canal usa animação

Modelo de capítulos:

```text
0:00 A regra
0:28 Regra 1
1:10 Como acontece
8:40 A última regra
10:20 Agora me conta
```

### Tags e categoria

Tags curtas, do próprio roteiro. Categoria coerente com animação e entretenimento. Público: o vídeo declara que não é conteúdo infantil, porque terror e sobrevivência deste canal não são feitos para criança.

## 14. Publicação automática

A publicação usa a YouTube Data API v3, com OAuth da conta dona do canal. A fábrica pede essa autorização uma vez e guarda o consentimento. Upload, thumbnail e banner só rodam com esse consentimento gravado.

Escopos necessários:

- `https://www.googleapis.com/auth/youtube.upload` para enviar vídeo e thumbnail
- `https://www.googleapis.com/auth/youtube` para banner, descrição do canal e ajuste de metadados

### O que sobe em cada vídeo

1. `videos.insert` envia o MP4 e os metadados: título, descrição, tags, categoria, idioma, privacidade, público e a declaração de mídia sintética quando ela se aplicar.
2. A fábrica espera o processamento.
3. `thumbnails.set` aplica a thumbnail daquele vídeo.
4. Se a bíblia usar playlist, o vídeo entra na playlist do formato.
5. `publicacao.json` grava o id, o horário e a privacidade.

A privacidade nunca fica implícita. Pedido sem privacidade pode nascer público. A fábrica sempre envia o valor da bíblia.

Para publicar mais tarde, o vídeo sobe como privado com horário de publicação. O YouTube torna o vídeo público nesse horário.

Projetos de API ainda não verificados podem enviar vídeo público ou não listado. A verificação continua necessária quando a cota padrão não bastar. A cota padrão de envio é 100 vídeos por dia, em faixa própria. Thumbnail custa 50 unidades. Banner custa 50. Descrição do canal custa 50. Uma publicação diária cabe nessa cota com folga.

### Modos

**Ensaio.** A fábrica gera a pasta completa e não chama o YouTube.

**Privado.** Envia como privado, com thumbnail, para você assistir no Studio.

**Automático.** Envia na privacidade da bíblia, aplica a thumbnail e registra. Esse modo só liga depois de uma sequência de ensaios em que título, voz, thumbnail e duração passaram na conferência.

Mesmo no modo automático, a fábrica para se:

- a premissa repetir uma já usada
- o arquivo de vídeo estiver incompleto
- a thumbnail não existir
- o canal autorizado não for o da bíblia
- a declaração de público infantil estiver vazia

## 15. Declaração de IA e regras do canal

Animação claramente irreal, como boneco palito ou desenho de terror, em geral não exige o rótulo de conteúdo sintético realista. Cena que pareça filmagem real de pessoa, lugar ou acontecimento exige. Nesse caso a fábrica marca `status.containsSyntheticMedia` como verdadeiro no envio.

A descrição do canal e a de cada vídeo dizem que a história é ficção.

O YouTube avalia o canal pelo conjunto. Vídeo com a mesma situação, o mesmo desfecho e a mesma embalagem, um atrás do outro, entra na regra de conteúdo inautêntico e pode ficar sem monetização. Por isso a trava de repetição faz parte da publicação, junto com o envio.

A fábrica não:

- copia roteiro, thumbnail ou vídeo de outro canal
- publica relato inventado como caso real
- compra view, like ou comentário
- dispara comentário automático
- usa a API para qualquer ação que você não autorizou

## 16. Primeira montagem

Faça nesta ordem.

1. Escolha o formato A ou o formato B e escreva a bíblia.
2. Instale os modelos locais de linguagem, voz, imagem e, se a placa couber, vídeo. Confira que cada um responde sem rede.
3. Gere três roteiros em modo ensaio. Leia os três. Ajuste a bíblia até o texto soar como o canal, não como modelo genérico.
4. Feche um vídeo inteiro em ensaio: voz, imagem, montagem, thumbnail, título e descrição.
5. Crie o canal no YouTube, verifique o telefone e autorize a API.
6. Gere banner e avatar. Aplique o avatar no Studio. Deixe a fábrica publicar banner e descrição.
7. Envie o primeiro vídeo como privado. Confira thumbnail, capítulos e declaração de público.
8. Só então ligue o modo automático, com um vídeo por dia.

## 17. Rotina de um dia no modo automático

1. A fábrica lê a bíblia e o registro.
2. Escolhe uma premissa inédita.
3. Escreve o roteiro na GPU e passa na trava.
4. Gera voz, cenas, clipes e montagem.
5. Gera thumbnail, título e descrição.
6. Confere duração, arquivos e canal.
7. Publica e grava o id.
8. Acrescenta a premissa à lista de usadas.

Se qualquer passo falhar, o dia termina sem publicação. Vídeo pela metade não sobe.

## 18. Conferência antes de considerar um vídeo pronto

- O formato é o da bíblia, do primeiro ao último minuto.
- A premissa não repete as anteriores.
- A voz é a voz do canal.
- O personagem e o lugar se mantêm.
- A thumbnail é nova e legível no celular.
- Título, descrição e capítulos falam do mesmo vídeo.
- A descrição diz que é ficção.
- O público está declarado.
- No modo privado ou automático, o id do YouTube ficou gravado.

## 19. O que este manual deixa para a construção

O código ainda não está neste repositório. A construção segue este manual, nesta ordem: bíblia, roteiro local, trava de repetição, voz, imagem, montagem, pacote do canal, publicação.

A primeira versão útil é o modo ensaio de um formato só, com um vídeo completo saindo da GPU local. A publicação automática entra depois que esse vídeo existir e o canal estiver autorizado.
