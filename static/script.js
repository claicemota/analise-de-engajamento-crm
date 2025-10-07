// Aguarda o documento HTML ser totalmente carregado
document.addEventListener('DOMContentLoaded', () => {

    // --- SEÇÃO DE REFERÊNCIAS ---
    const telas = document.querySelectorAll('.tela');
    const btnEntrar = document.getElementById('btn-entrar');
    const btnSair = document.getElementById('btn-sair');
    const inputNome = document.getElementById('input-nome');
    const saudacao = document.getElementById('saudacao');

    const btnIrDiario = document.getElementById('btn-ir-diario');
    // Botões do dashboard
    const btnIrRecursos = document.getElementById('btn-ir-recursos');
    const btnIrAjuda = document.getElementById('btn-ir-ajuda');

    const btnSalvarDiario = document.getElementById('btn-salvar-diario');
    const moodButtons = document.querySelectorAll('.mood-btn');
    
    // Botões de voltar
    const btnsVoltar = document.querySelectorAll('.btn-voltar');
    
    // Botões de simulação da tela de ajuda
    const btnsSimulacao = document.querySelectorAll('.btn-simulacao');

    // Função para mostrar uma tela específica
    function mostrarTela(idTela) {
        telas.forEach(tela => {
            tela.style.display = (tela.id === idTela) ? 'block' : 'none';
        });
    }

    // --- LÓGICA DE NAVEGAÇÃO ---

    // 1. Ao clicar em "Entrar"
    btnEntrar.addEventListener('click', () => {
        const nome = inputNome.value;
        saudacao.textContent = (nome.trim() !== '') ? `Olá, ${nome}!` : 'Olá, Visitante!';
        mostrarTela('tela-dashboard');
    });

    // 2. Navegação a partir do Dashboard
    btnIrDiario.addEventListener('click', () => mostrarTela('tela-diario'));
    btnIrRecursos.addEventListener('click', () => mostrarTela('tela-recursos'));
    btnIrAjuda.addEventListener('click', () => mostrarTela('tela-ajuda'));

    // 3. Botão para salvar o registro do diário
    btnSalvarDiario.addEventListener('click', () => {
        alert('Seu registro foi salvo com sucesso! Lembre-se, cuidar de si é um ato diário.');
        mostrarTela('tela-dashboard');
    });
    
    // 4. Lógica para TODOS os botões de "Voltar"
    btnsVoltar.forEach(btn => {
        btn.addEventListener('click', () => {
            const telaAlvo = btn.getAttribute('data-target');
            mostrarTela(telaAlvo);
        });
    });

    // 5. Botão de Sair
    btnSair.addEventListener('click', () => {
        inputNome.value = '';
        mostrarTela('tela-login');
    });

    // 6. Lógica para os botões de simulação de "Solicitar Contato"
    btnsSimulacao.forEach(btn => {
        btn.addEventListener('click', () => {
            alert('Solicitação enviada (simulação)! O profissional entrará em contato em breve. Lembre-se, isto é apenas um protótipo.');
        });
    });


    // --- LÓGICA EXTRA DO DIÁRIO ---
    moodButtons.forEach(button => {
        button.addEventListener('click', () => {
            moodButtons.forEach(btn => btn.classList.remove('selected'));
            button.classList.add('selected');
        });
    });

    // Inicia o aplicativo mostrando a tela de login
    mostrarTela('tela-login');
});