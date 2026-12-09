// Barreira: sem token válido, volta pro login
if (!Auth.estaLogado()) {
  window.location.href = 'login.html';
}

const $ = (id) => document.getElementById(id);

const form = $('formPerfil');
const msg = $('formMsg');
const btnSalvar = $('btnSalvar');
const fotoInput = $('fotoInput');
const fotoPreview = $('fotoPreview');
const lista = $('listaCuriosidades');
const MAX_CURIOSIDADES = 8;
const MAX_FOTO_MB = 2;

let fotoNova = null;      // arquivo escolhido (ainda não enviado)
let alterado = false;     // controla aviso de "sair sem salvar"

// ----- Mensagens -----
function mostrarMsg(texto, ok = false) {
  msg.textContent = texto;
  msg.classList.toggle('ok', ok);
  msg.classList.add('visivel');
}

// ----- Foto -----
function urlDaFoto(caminho) {
  if (!caminho) return 'img/logo.png';
  return caminho.startsWith('http') ? caminho : `${API_URL}${caminho}`;
}

$('btnFoto').addEventListener('click', () => fotoInput.click());

fotoInput.addEventListener('change', () => {
  const arquivo = fotoInput.files[0];
  if (!arquivo) return;

  if (!['image/jpeg', 'image/png', 'image/webp'].includes(arquivo.type)) {
    mostrarMsg('Use uma imagem JPG, PNG ou WEBP.');
    fotoInput.value = '';
    return;
  }
  if (arquivo.size > MAX_FOTO_MB * 1024 * 1024) {
    mostrarMsg(`A foto precisa ter no máximo ${MAX_FOTO_MB} MB.`);
    fotoInput.value = '';
    return;
  }

  msg.classList.remove('visivel');
  fotoNova = arquivo;
  fotoPreview.src = URL.createObjectURL(arquivo);
  alterado = true;
});

// ----- Curiosidades (lista dinâmica) -----
function adicionarCuriosidade(texto = '') {
  if (lista.children.length >= MAX_CURIOSIDADES) {
    mostrarMsg(`Máximo de ${MAX_CURIOSIDADES} curiosidades.`);
    return;
  }

  const linha = document.createElement('div');
  linha.className = 'curiosidade-linha';

  const input = document.createElement('input');
  input.type = 'text';
  input.maxLength = 140;
  input.placeholder = 'Escreva uma curiosidade';
  input.value = texto;

  const remover = document.createElement('button');
  remover.type = 'button';
  remover.className = 'btn-remover';
  remover.setAttribute('aria-label', 'Remover curiosidade');
  remover.textContent = '✕';
  remover.addEventListener('click', () => {
    linha.remove();
    alterado = true;
  });

  linha.append(input, remover);
  lista.appendChild(linha);
}

$('btnAddCuriosidade').addEventListener('click', () => {
  adicionarCuriosidade();
  lista.lastElementChild.querySelector('input').focus();
});

// ----- Contador da bio -----
const bio = $('bio');
const contBio = $('contBio');
bio.addEventListener('input', () => (contBio.textContent = bio.value.length));

// ----- Detectar alterações -----
form.addEventListener('input', () => (alterado = true));

window.addEventListener('beforeunload', (e) => {
  if (alterado) {
    e.preventDefault();
    e.returnValue = '';
  }
});

// ----- Carregar dados da API -----
async function carregar() {
  try {
    // >>> ROTA QUE DEVOLVE O INTEGRANTE LOGADO <<<
    const { data: u } = await api.get('/user/my_info');

    // >>> NOMES DOS CAMPOS: ajuste conforme a sua API <<<
    $('nome').value = u.name || '';
    $('funcao').value = u.funcao || '';
    bio.value = u.biotext || '';
    contBio.textContent = bio.value.length;
    $('idade').value = u.years_old ?? '';
    $('cidade').value = u.cidade || '';
    $('instrumento').value = u.description || '';
    $('desde').value = u.fisrt_on ?? '';
    $('instagram').value = u.social_link || '';
    fotoPreview.src = urlDaFoto(u.avatar_url);

    (u.curiosidades || []).forEach(c => adicionarCuriosidade(c));
    if (!lista.children.length) adicionarCuriosidade();

    alterado = false;
  } catch (erro) {
    if (!erro.response || erro.response.status !== 401) {
      mostrarMsg('Não foi possível carregar seus dados agora.');
    }
  }

  $('corpo').classList.remove('painel-oculto');
}

carregar();

// ----- Salvar -----
function traduzirErro(erro) {
  if (!erro.response) return 'Sem conexão com a API.';
  switch (erro.response.status) {
    case 400:
    case 422: return 'Alguns dados são inválidos. Confira os campos.';
    case 403: return 'Você não tem permissão para editar este perfil.';
    case 413: return 'A foto é grande demais.';
    default:  return 'Não foi possível salvar. Tente novamente.';
  }
}

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  msg.classList.remove('visivel');

  const nome = $('nome').value.trim();
  if (!nome) {
    mostrarMsg('O nome não pode ficar vazio.');
    $('nome').focus();
    return;
  }

  const instagram = $('instagram').value.trim();
  if (instagram && !/^https?:\/\//i.test(instagram)) {
    mostrarMsg('O link do Instagram precisa começar com https://');
    $('instagram').focus();
    return;
  }

  const curiosidades = [...lista.querySelectorAll('input')]
    .map(i => i.value.trim())
    .filter(Boolean);

  const dados = {
    name: nome,
    avatar_url: '',
    funcao: $('funcao').value.trim(),
    biotext: bio.value.trim(),
    years_old: $('idade').value === '' ? null : Number($('idade').value),
    city: $('cidade').value.trim(),
    description: $('instrumento').value.trim(),
    fisrt_on: $('desde').value === '' ? null : Number($('desde').value),
    social_link: instagram,
    ins: curiosidades
  };

  btnSalvar.disabled = true;
  btnSalvar.textContent = 'Salvando...';

  try {
    // >>> ROTA PARA SALVAR OS DADOS (PUT ou PATCH) <<<
    await api.patch('/user/update', dados);

    /* Foto vai separada, como arquivo (multipart)
    if (fotoNova) {
      const formData = new FormData();
      // >>> NOME DO CAMPO QUE A API ESPERA PARA O ARQUIVO <<<
      formData.append('foto', fotoNova);

      // >>> ROTA DE UPLOAD DA FOTO <<<
      const { data } = await api.post('/me/foto', formData);

      if (data && data.foto) fotoPreview.src = urlDaFoto(data.foto);
      fotoNova = null;
      fotoInput.value = '';
    }*/

    alterado = false;
    mostrarMsg('Perfil atualizado com sucesso!', true);
    window.scrollTo({ top: document.body.scrollHeight, behavior: 'smooth' });
  } catch (erro) {
    mostrarMsg(traduzirErro(erro));
  } finally {
    btnSalvar.disabled = false;
    btnSalvar.textContent = 'Salvar alterações';
  }
});

// ----- Sair -----
$('btnSair').addEventListener('click', () => Auth.sair());