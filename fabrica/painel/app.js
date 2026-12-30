const estado = { video: null };

function seguro(texto) {
  return String(texto ?? "").replace(/[&<>"']/g, (letra) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
  }[letra]));
}

function aviso(texto) {
  const no = document.getElementById("aviso");
  no.hidden = !texto;
  no.textContent = texto || "";
}

async function ler(url, opcoes) {
  const resposta = await fetch(url, opcoes);
  const dados = await resposta.json();
  if (!resposta.ok) throw new Error(dados.erro || "Não foi possível falar com a fábrica.");
  return dados;
}

function passoAtual(dados) {
  if (dados.rodando) return "A fábrica está trabalhando em " + dados.rodando + ".";
  if (!dados.preparado) return "Falta preparar a bíblia e as licenças desta máquina.";
  if (!dados.atual) return "Nenhum vídeo ainda. Escolha um nome e rode o ensaio.";
  return dados.atual.rotulo;
}

function desenhar(dados) {
  document.getElementById("modo").textContent = dados.modo === "ensaio" ? "modo ensaio" : dados.modo;
  const agora = document.getElementById("agora");
  const canal = dados.biblia ? "Canal: " + dados.biblia.nome : "Canal ainda sem bíblia";
  const detalheErro = dados.atual && dados.atual.estado === "falhou"
    ? dados.atual.motivo_falha
    : "";
  agora.innerHTML = `<p class="olho">${seguro(canal)}</p><strong>${seguro(passoAtual(dados))}</strong><p class="ajuda">${seguro(detalheErro || "A tela atualiza sozinha enquanto o ensaio roda.")}</p>`;

  const atual = dados.atual;
  document.getElementById("passos").innerHTML = dados.passos.map((passo) => {
    let classe = "";
    if (atual && atual.passo === passo.id) classe = "atual";
    else if (atual && dados.passos.findIndex((item) => item.id === atual.passo) > dados.passos.findIndex((item) => item.id === passo.id)) classe = "feito";
    if (atual && atual.estado === "video_aprovado") classe = "feito";
    return `<li class="${classe}"><strong>${seguro(passo.nome)}</strong><div class="ajuda">${seguro(passo.explica)}</div></li>`;
  }).join("");

  const placa = dados.gpu || {};
  const nomes = { nvidia: "NVIDIA", intel: "Intel", amd: "AMD" };
  document.getElementById("gpu").textContent = placa.gpu
    ? "Placa " + (nomes[placa.tipo] || placa.tipo) + " encontrada: " + placa.nome + ". O download usa o pacote dessa placa."
    : "Nenhuma placa de vídeo apareceu. O download ainda acontece, e a geração usa o processador.";
  document.getElementById("dependencias").innerHTML = (dados.dependencias || []).map((item) => (
    `<li><span>${seguro(item.nome)}<div class="ajuda">${seguro(item.para)} · ${seguro(item.tamanho)}</div></span><span class="${item.ok ? "ok" : "falta"}">${item.ok ? "pronto" : "faltando"}</span></li>`
  )).join("");
  const instalacao = dados.instalacao || {};
  document.getElementById("instalacao").textContent = instalacao.erro || instalacao.mensagem || "Nada sendo baixado agora.";
  const botaoBaixar = document.getElementById("baixar");
  botaoBaixar.disabled = Boolean(instalacao.rodando);
  botaoBaixar.onclick = async () => {
    try {
      await ler("/api/baixar", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}" });
      aviso("");
      await atualizar();
    } catch (erro) {
      aviso(erro.message);
    }
  };

  document.getElementById("motores").innerHTML = dados.motores.map((motor) => (
    `<li><span>${seguro(motor.nome)}<div class="ajuda">${seguro(motor.para)}</div></span><span class="${motor.ok ? "ok" : "falta"}">${motor.ok ? "ligado" : "faltando"}</span></li>`
  )).join("");

  const preparo = document.getElementById("preparo");
  if (dados.preparado) {
    preparo.innerHTML = `<p class="ok">Bíblia e licenças prontas.</p>`;
  } else {
    preparo.innerHTML = `<p class="ajuda">${seguro(dados.biblia_erro || "A bíblia de exemplo ainda não foi copiada.")}</p><button type="button" id="preparar">Preparar bíblia e licenças</button>`;
    document.getElementById("preparar").onclick = async () => {
      try {
        desenhar(await ler("/api/preparar", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}" }));
        aviso("");
      } catch (erro) {
        aviso(erro.message);
      }
    };
  }

  const vazio = document.getElementById("historico-vazio");
  const tabela = document.getElementById("tabela");
  vazio.hidden = dados.videos.length > 0;
  vazio.textContent = dados.preparado
    ? "Nenhum vídeo ainda. Escolha um nome e rode o primeiro ensaio."
    : "Nenhum vídeo ainda. Prepare a bíblia e rode o primeiro ensaio.";
  tabela.hidden = dados.videos.length === 0;
  tabela.querySelector("tbody").innerHTML = dados.videos.map((video) => (
    `<tr data-id="${seguro(video.id)}"><td data-label="Vídeo">${seguro(video.id)}</td><td data-label="Estado">${seguro(video.rotulo)}</td><td data-label="Título">${seguro(video.titulo || "—")}</td><td data-label="Lugar">${seguro(video.lugar || "—")}</td></tr>`
  )).join("");
  tabela.querySelectorAll("tr").forEach((linha) => {
    linha.onclick = () => abrir(linha.dataset.id);
  });

  const eventos = dados.historico.length ? dados.historico : [];
  document.getElementById("eventos").innerHTML = eventos.length
    ? eventos.map((evento) => `<li><strong>${seguro(evento.video_id || "fábrica")}</strong> · ${seguro(evento.mensagem)}<div class="ajuda">${seguro(evento.em)}</div></li>`).join("")
    : `<li class="ajuda">Quando um ensaio começar, cada passo aparece aqui.</li>`;

  if (atual) mostrar(atual, dados);
}

async function mostrar(video, dados) {
  estado.video = video.id;
  const detalhe = document.getElementById("detalhe");
  detalhe.hidden = false;
  document.getElementById("ficha").innerHTML = `<p><strong>${seguro(video.titulo || video.id)}</strong></p><p class="ajuda">${seguro(video.rotulo)}${video.gancho ? " · " + seguro(video.gancho) : ""}</p>${video.motivo_falha ? `<p class="aviso">${seguro(video.motivo_falha)}</p>` : ""}`;
  const acoes = document.getElementById("aprovacao");
  if (video.estado === "roteiro_pronto") {
    acoes.innerHTML = `<form id="aprovar-roteiro"><label>Sua marca para aprovar o roteiro</label><input name="marca" required><button>Aprovar roteiro</button></form>`;
    document.getElementById("aprovar-roteiro").onsubmit = (evento) => aprovar(evento, "roteiro");
  } else if (video.estado === "pacote_pronto") {
    acoes.innerHTML = `<form id="aprovar-video"><label>Sua marca para aprovar o vídeo</label><input name="marca" required><button>Aprovar vídeo</button></form>`;
    document.getElementById("aprovar-video").onsubmit = (evento) => aprovar(evento, "video");
  } else if (video.estado === "falhou") {
    acoes.innerHTML = `<button type="button" id="retomar">Retomar este vídeo</button>`;
    document.getElementById("retomar").onclick = () => ensaiar(video.id);
  } else {
    acoes.innerHTML = "";
  }

  const roteiro = document.getElementById("roteiro");
  if (video.arquivos.roteiro) {
    roteiro.hidden = false;
    roteiro.textContent = await (await fetch(`/midia/${video.id}/roteiro.md`)).text();
  } else {
    roteiro.hidden = true;
  }
  const player = document.getElementById("player");
  player.hidden = !video.arquivos.video;
  if (video.arquivos.video) player.src = `/midia/${video.id}/video.mp4`;
  const thumb = document.getElementById("thumb");
  thumb.hidden = !video.arquivos.thumb;
  if (video.arquivos.thumb) thumb.src = `/midia/${video.id}/thumb.jpg`;
}

async function abrir(id) {
  try {
    desenhar(await ler("/api/video/" + id));
  } catch (erro) {
    aviso(erro.message);
  }
}

async function ensaiar(id) {
  try {
    await ler("/api/ensaio", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ id }) });
    aviso("");
    await atualizar();
  } catch (erro) {
    aviso(erro.message);
  }
}

async function aprovar(evento, tipo) {
  evento.preventDefault();
  const marca = new FormData(evento.target).get("marca");
  try {
    await ler("/api/aprovar", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ id: estado.video, tipo, marca }) });
    await ensaiar(estado.video);
  } catch (erro) {
    aviso(erro.message);
  }
}

async function atualizar() {
  const url = estado.video ? "/api/video/" + estado.video : "/api/painel";
  desenhar(await ler(url));
}

document.getElementById("novo").onsubmit = (evento) => {
  evento.preventDefault();
  ensaiar(document.getElementById("video-id").value.trim());
};

atualizar().catch((erro) => aviso(erro.message));
setInterval(() => atualizar().catch(() => {}), 2000);
