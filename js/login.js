const form = document.getElementById('formLogin');
const emailInput = document.getElementById('email');
const senhaInput = document.getElementById('senha');
const msg = document.getElementById('loginMsg');
const btnEntrar = document.getElementById('btnEntrar');

function mostrarMsg(texto, ok = false) {
  msg.textContent = texto;
  msg.classList.toggle('ok', ok);
  msg.classList.add('visivel');
}

// Se já estiver logado, vai direto pro painel
if (Auth.estaLogado()) {
  window.location.href = 'painel.html';
}

// Mostrar / esconder senha
document.getElementById('verSenha').addEventListener('click', () => {
  senhaInput.type = senhaInput.type === 'password' ? 'text' : 'password';
});

// Traduz os erros da API
function traduzirErro(erro) {
  if (!erro.response) {
    return 'Não foi possível conectar à API. Verifique sua internet.';
  }
  switch (erro.response.status) {
    case 400:
    case 401:
      return 'E-mail ou senha incorretos.';
    case 429:
      return 'Muitas tentativas. Aguarde um pouco e tente de novo.';
    case 500:
      return 'Erro no servidor. Tente novamente mais tarde.';
    default:
      return 'Não foi possível entrar. Tente novamente.';
  }
}

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  msg.classList.remove('visivel');

  const email = emailInput.value.trim();
  const senha = senhaInput.value;

  if (!email || !senha) {
    mostrarMsg('Preencha o e-mail e a senha.');
    return;
  }

  btnEntrar.disabled = true;
  btnEntrar.textContent = 'Entrando...';

  try {
    // >>> ROTA E CAMPOS DA SUA API <<<
    const resposta = await api.post('/auth/login', { email, password: senha });

    // >>> NOME DO CAMPO DO TOKEN NA RESPOSTA (token, accessToken, access_token...) <<<
    const token = resposta.data.access_token;

    if (!token) {
      mostrarMsg('A API não devolveu o token.');
      return;
    }

    Auth.salvarToken(token);
    window.location.href = 'painel.html';
  } catch (erro) {
    mostrarMsg(traduzirErro(erro));
  } finally {
    btnEntrar.disabled = false;
    btnEntrar.textContent = 'Entrar';
  }
});