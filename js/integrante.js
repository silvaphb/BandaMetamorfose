const $ = (id) => document.getElementById(id);

// Esta página é pública: usamos o axios direto (sem o token do api.js),
// assim, mesmo que exista um token vencido no navegador, nada derruba a página.
const http = axios.create({ baseURL: API_URL, timeout: 10000 });

// ----- Estados da página -----
function mostrar(estado) {
  $('estadoCarregando').hidden = estado !== 'carregando';
  $('estadoErro').hidden = estado !== 'erro';
  $('conteudo').hidden = estado !== 'conteudo';
}

function mostrarErro(titulo, texto) {
  $('erroTitulo').textContent = titulo;
  $('erroTexto').textContent = texto;
  mostrar('erro');
}

// ----- Utilidades -----
function urlDaFoto(caminho) {
  if (!caminho) return 'img/logo.png';
  return caminho.startsWith('http') ? caminho : `${API_URL}${caminho}`;
}

// Só aceita links http(s), bloqueia coisas como "javascript:..."
function linkSeguro(url) {
  try {
    const u = new URL(url);
    return ['http:', 'https:'].includes(u.protocol) ? u.href : null;
  } catch {
    return null;
  }
}

function linkDoIntegrante(i) {
  // >>> CAMPO USADO NO LINK: slug (ex: "joao") ou o próprio nome <<<
  const chave = i.slug || i.nome;
  return `integrante.html?nome=${encodeURIComponent(chave)}`;
}

// ----- Preencher a página -----
function preencher(u) {
  document.title = `${u.nome} | METAMORFOSE`;

  const foto = $('pFoto');
  foto.src = urlDaFoto(u.foto);
  foto.alt = `Foto de ${u.nome}`;
  foto.onerror = () => { foto.src = 'img/logo.png'; };

  $('pFuncao').textContent = u.funcao || '';
  $('pNome').textContent = u.nome;

  // Bio: cada linha em branco vira um parágrafo
  const bio = $('pBio');
  bio.replaceChildren();
  (u.bio || '').split(/\n+/).filter(t => t.trim()).forEach(texto => {
    const p = document.createElement('p');
    p.className = 'perfil-bio';
    p.textContent = texto;
    bio.appendChild(p);
  });

  // Ficha: só mostra o que estiver preenchido
  const dados = [
    ['Idade', u.idade ? `${u.idade} anos` : ''],
    ['Cidade', u.cidade],
    ['Instrumento', u.instrumento],
    ['Na banda desde', u.desde]
  ].filter(([, valor]) => valor);

  const ul = $('pDados');
  ul.replaceChildren();
  dados.forEach(([rotulo, valor]) => {
    const li = document.createElement('li');
    const strong = document.createElement('strong');
    const span = document.createElement('span');
    strong.textContent = rotulo;
    span.textContent = valor;
    li.append(strong, span);
    ul.appendChild(li);
  });
  ul.hidden = dados.length === 0;

  // Curiosidades
  const curiosidades = u.curiosidades || [];
  const listaCur = $('pCuriosidades');
  listaCur.replaceChildren();
  curiosidades.forEach(texto => {
    const li = document.createElement('li');
    li.textContent = texto;
    listaCur.appendChild(li);
  });
  $('blocoCuriosidades').hidden = curiosidades.length === 0;

  // Instagram
  const redes = $('pRedes');
  redes.replaceChildren();
  const insta = u.instagram ? linkSeguro(u.instagram) : null;
  if (insta) {
    const a = document.createElement('a');
    a.href = insta;
    a.target = '_blank';
    a.rel = 'noopener noreferrer';
    a.className = 'btn btn-contorno';
    a.textContent = 'Instagram';
    redes.appendChild(a);
  }

  mostrar('conteudo');

  // Garante que os elementos com animação apareçam
  document.querySelectorAll('#conteudo .revelar').forEach(el => el.classList.add('visivel'));
}

// ----- Anterior / Próximo -----
async function carregarVizinhos(atual) {
  try {
    // >>> ROTA QUE LISTA TODOS OS INTEGRANTES <<<
    const { data: lista } = await http.get('/integrantes');
    if (!Array.isArray(lista) || lista.length < 2) return;

    const chaveAtual = (atual.slug || atual.nome).toLowerCase();
    const pos = lista.findIndex(i => (i.slug || i.nome).toLowerCase() === chaveAtual);
    if (pos === -1) return;

    const anterior = lista[(pos - 1 + lista.length) % lista.length];
    const proximo = lista[(pos + 1) % lista.length];

    const la = $('linkAnterior');
    la.href = linkDoIntegrante(anterior);
    la.hidden = false;

    const lp = $('linkProximo');
    lp.href = linkDoIntegrante(proximo);
    lp.hidden = false;
  } catch {
    // Se falhar, só ficam sem os botões. A página principal continua funcionando.
  }
}

// ----- Início -----
async function iniciar() {
  const nome = new URLSearchParams(window.location.search).get('nome');

  if (!nome || !nome.trim()) {
    mostrarErro('Nenhum integrante escolhido', 'Volte e clique em um dos integrantes da banda.');
    return;
  }

  try {
    // >>> ROTA PÚBLICA QUE BUSCA UM INTEGRANTE PELO NOME <<<
    const { data: u } = await http.get(`/integrantes/nome/${encodeURIComponent(nome.trim())}`);

    if (!u || !u.nome) {
      mostrarErro('Integrante não encontrado', 'Confira o endereço e tente de novo.');
      return;
    }

    preencher(u);
    carregarVizinhos(u);
  } catch (erro) {
    if (erro.response && erro.response.status === 404) {
      mostrarErro('Integrante não encontrado', 'Confira o endereço e tente de novo.');
    } else {
      mostrarErro('Não foi possível carregar', 'A API está fora do ar ou sem conexão. Tente de novo em instantes.');
    }
  }
}

iniciar();