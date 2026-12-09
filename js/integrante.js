const $ = (id) => document.getElementById(id);
const http = axios.create({ baseURL: API_URL, timeout: 10000 });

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

function urlDaFoto(caminho) {
  if (!caminho) return 'img/logo.png';

  try {
    const url = new URL(caminho, API_URL);
    return ['http:', 'https:'].includes(url.protocol) ? url.href : 'img/logo.png';
  } catch {
    return 'img/logo.png';
  }
}

function linkSeguro(valor) {
  try {
    const url = new URL(valor);
    return ['http:', 'https:'].includes(url.protocol) ? url.href : null;
  } catch {
    return null;
  }
}

function linkDoIntegrante(integrante) {
  return `integrante.html?nome=${encodeURIComponent(integrante.name)}`;
}

function preencher(integrante) {
  document.title = `${integrante.name} | METAMORFOSE`;

  const foto = $('pFoto');
  foto.src = urlDaFoto(integrante.avatar_url);
  foto.alt = `Foto de ${integrante.name}`;
  foto.onerror = () => {
    foto.onerror = null;
    foto.src = 'img/logo.png';
  };

  $('pFuncao').textContent = integrante.funcao || '';
  $('pNome').textContent = integrante.name;

  const bio = $('pBio');
  bio.replaceChildren();
  (integrante.biotext || '')
    .split(/\n+/)
    .map((texto) => texto.trim())
    .filter(Boolean)
    .forEach((texto) => {
      const paragrafo = document.createElement('p');
      paragrafo.className = 'perfil-bio';
      paragrafo.textContent = texto;
      bio.appendChild(paragrafo);
    });

  const dados = [
    ['Idade', integrante.years_old > 0 ? `${integrante.years_old} anos` : ''],
    ['Cidade natal', integrante.city],
    ['Instrumento', integrante.instrument || integrante.description],
    ['Na banda desde', integrante.first_on]
  ].filter(([, valor]) => valor);

  const listaDados = $('pDados');
  listaDados.replaceChildren();
  dados.forEach(([rotulo, valor]) => {
    const item = document.createElement('li');
    const nomeCampo = document.createElement('strong');
    const valorCampo = document.createElement('span');
    nomeCampo.textContent = rotulo;
    valorCampo.textContent = valor;
    item.append(nomeCampo, valorCampo);
    listaDados.appendChild(item);
  });
  listaDados.hidden = dados.length === 0;

  const curiosidades = Array.isArray(integrante.ins) ? integrante.ins : [];
  const listaCuriosidades = $('pCuriosidades');
  listaCuriosidades.replaceChildren();
  curiosidades.filter(Boolean).forEach((curiosidade) => {
    const item = document.createElement('li');
    item.textContent = curiosidade;
    listaCuriosidades.appendChild(item);
  });
  $('blocoCuriosidades').hidden = curiosidades.length === 0;

  const instagram = linkSeguro(integrante.social_link);
  const redes = $('pRedes');
  redes.replaceChildren();
  if (instagram) {
    const link = document.createElement('a');
    link.href = instagram;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    link.className = 'btn btn-contorno';
    link.textContent = 'Instagram';
    redes.appendChild(link);
  }

  mostrar('conteudo');
  document.querySelectorAll('#conteudo .revelar').forEach((elemento) => {
    elemento.classList.add('visivel');
  });
}

async function carregarVizinhos(atual) {
  try {
    const { data: integrantes } = await http.get('/user/all');
    if (!Array.isArray(integrantes) || integrantes.length < 2) return;

    const posicao = integrantes.findIndex((integrante) => integrante.id === atual.id);
    if (posicao < 0) return;

    const anterior = integrantes[(posicao - 1 + integrantes.length) % integrantes.length];
    const proximo = integrantes[(posicao + 1) % integrantes.length];
    const linkAnterior = $('linkAnterior');
    const linkProximo = $('linkProximo');
    linkAnterior.href = linkDoIntegrante(anterior);
    linkProximo.href = linkDoIntegrante(proximo);
    linkAnterior.hidden = false;
    linkProximo.hidden = false;
  } catch (erro) {
    console.error('Não foi possível carregar a navegação entre integrantes.', erro);
  }
}

async function iniciar() {
  const nome = new URLSearchParams(window.location.search).get('nome')?.trim();
  if (!nome) {
    mostrarErro('Nenhum integrante escolhido', 'Volte e clique em um dos integrantes da banda.');
    return;
  }

  try {
    const { data: integrante } = await http.get('/user/by_name', { params: { name: nome } });
    if (!integrante || !integrante.name) {
      mostrarErro('Integrante não encontrado', 'Confira o endereço e tente de novo.');
      return;
    }

    preencher(integrante);
    carregarVizinhos(integrante);
  } catch (erro) {
    if (erro.response?.status === 404) {
      mostrarErro('Integrante não encontrado', 'Confira o endereço e tente de novo.');
    } else {
      mostrarErro('Não foi possível carregar', 'A API está fora do ar ou sem conexão. Tente de novo em instantes.');
    }
  }
}

iniciar();