document.addEventListener('DOMContentLoaded', () => {
  // Evento 1: mostrar e esconder o "como cuidar"
  const botao = document.querySelector('#botao-como-cuidar');
  const texto = document.querySelector('#como-cuidar');

  if (botao && texto) {
    botao.addEventListener('click', () => {
      texto.classList.toggle('escondido');
      if (texto.classList.contains('escondido')) {
        botao.textContent = 'Mostrar como cuidar';
      } else {
        botao.textContent = 'Esconder como cuidar';
      }
    });
  }

  // Evento 2: treino de regador (um minijogo!)
  const alvo = document.querySelector('#alvo');
  const placar = document.querySelector('#placar');

  if (alvo && placar) {
    let gotas = 0;
    alvo.addEventListener('click', () => {
      gotas += 1;
      placar.textContent = gotas;
      if (gotas === 10) {
        alert('🏆 10 gotas! Você é um(a) jardineiro(a) craque!');
      }
    });
  }
});
