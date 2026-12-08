// >>> URL DA SUA API <<<
const API_URL = 'https://bandametamorfosewebsite.onrender.com/api/v1/';

const CHAVE_TOKEN = 'SMETA@MORFO$SE_K3Y';

// ----- Token -----
const Auth = {
  salvarToken(token) {
    localStorage.setItem(CHAVE_TOKEN, token);
  },

  pegarToken() {
    return localStorage.getItem(CHAVE_TOKEN);
  },

  removerToken() {
    localStorage.removeItem(CHAVE_TOKEN);
  },

  // Lê o conteúdo (payload) do JWT sem precisar de biblioteca
  lerPayload() {
    const token = this.pegarToken();
    if (!token) return null;
    try {
      const base64 = token.split('.')[1].replace(/-/g, '+').replace(/_/g, '/');
      const json = decodeURIComponent(
        atob(base64).split('').map(c => '%' + c.charCodeAt(0).toString(16).padStart(2, '0')).join('')
      );
      return JSON.parse(json);
    } catch {
      return null;
    }
  },

  // O token existe e ainda não expirou?
  estaLogado() {
    const payload = this.lerPayload();
    if (!payload) return false;
    if (payload.exp && payload.exp * 1000 < Date.now()) {
      this.removerToken();
      return false;
    }
    return true;
  },

  sair() {
    this.removerToken();
    window.location.href = 'login.html';
  }
};

// ----- Axios -----
const api = axios.create({
  baseURL: API_URL,
  timeout: 10000
});

// Antes de cada requisição: coloca o token no cabeçalho
api.interceptors.request.use((config) => {
  const token = Auth.pegarToken();
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Depois de cada resposta: se a API disser que o token é inválido, desloga
api.interceptors.response.use(
  (resposta) => resposta,
  (erro) => {
    const naTelaDeLogin = window.location.pathname.endsWith('login.html');
    if (erro.response && erro.response.status === 401 && !naTelaDeLogin) {
      Auth.sair();
    }
    return Promise.reject(erro);
  }
);