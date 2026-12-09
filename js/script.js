const menuToggle = document.getElementById('menuToggle');
const navLinks = document.getElementById('navLinks');

if (menuToggle) {
  menuToggle.addEventListener('click', () => {
    navLinks.classList.toggle('aberto');
  });

  navLinks.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => navLinks.classList.remove('aberto'));
  });
}

const elementos = document.querySelectorAll('.revelar');

const observador = new IntersectionObserver((entradas) => {
  entradas.forEach(entrada => {
    if (entrada.isIntersecting) {
      entrada.target.classList.add('visivel');
      observador.unobserve(entrada.target);
    }
  });
}, { threshold: 0.15 });

elementos.forEach(el => observador.observe(el));

const ano = document.getElementById('ano');
if (ano) ano.textContent = new Date().getFullYear();

// func da galeria de midia
const filtros = document.querySelectorAll('.filtro');
const itensGaleria = document.querySelectorAll('.galeria-item');
const lightbox = document.getElementById('lightbox');

if (lightbox) {
  const lbImagem = document.getElementById('lbImagem');
  const lbLegenda = document.getElementById('lbLegenda');
  let visiveis = [...itensGaleria];
  let atual = 0;

  filtros.forEach(botao => {
    botao.addEventListener('click', () => {
      filtros.forEach(b => b.classList.remove('ativo'));
      botao.classList.add('ativo');

      const escolhido = botao.dataset.filtro;

      itensGaleria.forEach(item => {
        const mostrar = escolhido === 'todos' || item.dataset.show === escolhido;
        item.classList.toggle('oculto', !mostrar);
      });

      visiveis = [...itensGaleria].filter(i => !i.classList.contains('oculto'));
    });
  });

  function mostrarFoto(indice) {
    atual = (indice + visiveis.length) % visiveis.length;
    const img = visiveis[atual].querySelector('img');
    lbImagem.src = img.src;
    lbImagem.alt = img.alt;
    lbLegenda.textContent = img.dataset.legenda || '';
  }

  function abrir(indice) {
    mostrarFoto(indice);
    lightbox.classList.add('aberto');
    lightbox.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  function fechar() {
    lightbox.classList.remove('aberto');
    lightbox.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  itensGaleria.forEach(item => {
    item.addEventListener('click', () => {
      abrir(visiveis.indexOf(item));
    });
  });

  document.getElementById('lbFechar').addEventListener('click', fechar);
  document.getElementById('lbAnterior').addEventListener('click', () => mostrarFoto(atual - 1));
  document.getElementById('lbProximo').addEventListener('click', () => mostrarFoto(atual + 1));

  lightbox.addEventListener('click', (e) => {
    if (e.target === lightbox) fechar();
  });

  document.addEventListener('keydown', (e) => {
    if (!lightbox.classList.contains('aberto')) return;
    if (e.key === 'Escape') fechar();
    if (e.key === 'ArrowLeft') mostrarFoto(atual - 1);
    if (e.key === 'ArrowRight') mostrarFoto(atual + 1);
  });
}

// loja
const produto = document.getElementById('produto');

if (produto) {
  const WHATSAPP = '558681011602';

  const fotoPrincipal = document.getElementById('fotoPrincipal');
  const miniaturas = document.querySelectorAll('.miniatura');
  const tamanhos = document.querySelectorAll('.tamanho');
  const cores = document.querySelectorAll('.cor');
  const paletaCor = document.querySelector('.seletor-de-cor');
  const avisoTamanho = document.getElementById('avisoTamanho');
  const avisoCor = document.getElementById('avisoCor');
  const qtdEl = document.getElementById('qtd');
  const nome = document.getElementById('produtoNome').textContent;
  const preco = Number(document.querySelector('.produto-preco').dataset.preco).toFixed(2);

  let tamanhoEscolhido = null;
  let corEscolhida = null;
  let quantidade = 1;

  miniaturas.forEach(mini => {
    mini.addEventListener('click', () => {
      miniaturas.forEach(m => m.classList.remove('ativa'));
      mini.classList.add('ativa');
      fotoPrincipal.src = mini.dataset.src;
    });
  });

  tamanhos.forEach(botao => {
    botao.addEventListener('click', () => {
      tamanhos.forEach(b => b.classList.remove('ativo'));
      botao.classList.add('ativo');
      tamanhoEscolhido = botao.dataset.tam;
      avisoTamanho.classList.remove('visivel');
    });
  });

  cores.forEach(botao => {
    botao.addEventListener('click', () => {
      cores.forEach(c => c.classList.remove('ativo'));
      botao.classList.add('ativo');
      corEscolhida = botao.dataset.cor;
      if (corEscolhida == 'custom') {
        paletaCor.style.display = 'block';
      } else {
        paletaCor.style.display = 'none';
      }
      avisoTamanho.classList.remove('visivel');
    });
  });

  document.getElementById('mais').addEventListener('click', () => {
    if (quantidade < 10) quantidade++;
    qtdEl.textContent = quantidade;
  });

  document.getElementById('menos').addEventListener('click', () => {
    if (quantidade > 1) quantidade--;
    qtdEl.textContent = quantidade;
  });

  document.getElementById('btnComprar').addEventListener('click', () => {
    if (!tamanhoEscolhido) {
      avisoTamanho.classList.add('visivel');
      return;
    }

    if (!corEscolhida) {
      avisoCor.classList.add('visivel');
      return;
    }

    console.log(preco * quantidade);
    if (corEscolhida == "custom") {
      corEscolhida = paletaCor.textContent
    }

    const mensagem =
      `Olá! Quero comprar a ${nome}.\n\n` +
      `Tamanho: ${tamanhoEscolhido}\n` +
      `Quantidade: ${quantidade}\n` +
      `Cor: ${corEscolhida}\n` +
      `Valor unitário: R$${preco}\n` +
      `Valor total: R$${(preco * quantidade).toFixed(2)}`;

    const link = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(mensagem)}`;
    window.open(link, '_blank');
  });
}