const corpo = document.getElementById('corpo');

// Barreira 1: sem token válido, volta pro login
if (!Auth.estaLogado()) {
  window.location.href = 'login.html';
} else {
  iniciarPainel();
}

async function iniciarPainel() {
  try {
    // Barreira 2: pergunta pra API se o token realmente vale
    // >>> ROTA QUE DEVOLVE O USUÁRIO LOGADO (ex: /me, /auth/me, /users/me) <<<
    const resposta = await api.get('user/my_info');
    const usuario = resposta.data;

    document.getElementById('painelEmail').textContent =
      `Logado como ${usuario.email || usuario.nome || 'integrante'}`;
  } catch (erro) {
    // Se for 401, o interceptor já deslogou. Se for outro erro (API fora do ar):
    if (!erro.response || erro.response.status !== 401) {
      document.getElementById('painelEmail').textContent =
        'Não foi possível carregar seus dados agora.';
    }
  }

  corpo.classList.remove('painel-oculto');
}

// Sair
document.getElementById('btnSair').addEventListener('click', () => Auth.sair());