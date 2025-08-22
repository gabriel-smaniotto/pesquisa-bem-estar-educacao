// Estado da aplicação
let currentSection = 'home';
let currentQuestion = 0;
let respostas = {};
let perguntasEspecificas = [];
let instituicoes = [];
let usuarioLogado = null;

// Perguntas demográficas fixas
const perguntasDemograficas = [
    {
        id: 'genero',
        titulo: '1. Gênero',
        tipo: 'radio',
        opcoes: ['Feminino', 'Masculino', 'Outros', 'Prefiro não informar']
    },
    {
        id: 'faixa_etaria',
        titulo: '2. Faixa etária',
        tipo: 'radio',
        opcoes: ['Até 25 anos', '26 a 35 anos', '36 a 45 anos', '46 a 55 anos', 'Acima de 55 anos']
    },
    {
        id: 'escolaridade',
        titulo: '3. Nível de escolaridade (selecione o mais alto)',
        tipo: 'radio',
        opcoes: ['Educação básica incompleto', 'Educação básica completo', 'Graduação', 'Pós-graduação (Especialização)', 'Mestrado', 'Doutorado']
    },
    {
        id: 'tempo_atuacao',
        titulo: '4. Tempo de atuação na rede municipal',
        tipo: 'radio',
        opcoes: ['Menos de 1 ano', '1 a 5 anos', '6 a 10 anos', '11 a 20 anos', 'Mais de 20 anos']
    },
    {
        id: 'funcao_atual',
        titulo: '5. Função atual',
        tipo: 'radio',
        opcoes: ['Função Pedagógicas', 'Função de Gestão', 'Função técnica e de apoio']
    },
    {
        id: 'instituicao_id',
        titulo: '6. Selecione sua instituição',
        tipo: 'select',
        opcoes: [] // Será preenchido dinamicamente
    }
];

// Inicialização
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
    setupEventListeners();
    carregarEstatisticasGerais();
});

function initializeApp() {
    showSection('home');
    carregarInstituicoes();
}

function setupEventListeners() {
    // Navegação
    document.getElementById('iniciarPesquisaBtn').addEventListener('click', iniciarPesquisa);
    document.getElementById('loginBtn').addEventListener('click', () => showSection('login'));
    document.getElementById('proximoBtn').addEventListener('click', proximaPergunta);
    document.getElementById('voltarBtn').addEventListener('click', perguntaAnterior);
    document.getElementById('novaRespostaBtn').addEventListener('click', () => showSection('home'));
    
    // Login
    document.getElementById('loginForm').addEventListener('submit', handleLogin);
    document.getElementById('logoutBtn').addEventListener('click', handleLogout);
    
    // Compartilhar
    document.getElementById('compartilharBtn').addEventListener('click', compartilharResultado);
}

// Navegação entre seções
function showSection(sectionName) {
    // Esconder todas as seções
    document.querySelectorAll('.section').forEach(section => {
        section.classList.remove('active');
    });
    
    // Mostrar seção específica
    const targetSection = document.getElementById(sectionName + 'Section');
    if (targetSection) {
        targetSection.classList.add('active');
        currentSection = sectionName;
    }
}

// Carregar instituições
async function carregarInstituicoes() {
    try {
        const response = await fetch('/api/pesquisa/instituicoes');
        if (response.ok) {
            instituicoes = await response.json();
            // Atualizar pergunta de instituição
            const perguntaInstituicao = perguntasDemograficas.find(p => p.id === 'instituicao_id');
            perguntaInstituicao.opcoes = instituicoes.map(inst => ({
                value: inst.id,
                text: inst.nome
            }));
        }
    } catch (error) {
        console.error('Erro ao carregar instituições:', error);
        showToast('Erro ao carregar instituições', 'error');
    }
}

// Carregar estatísticas gerais
async function carregarEstatisticasGerais() {
    try {
        const response = await fetch('/api/pesquisa/estatisticas/geral');
        if (response.ok) {
            const stats = await response.json();
            document.getElementById('totalRespostas').textContent = stats.total_respostas;
        }
    } catch (error) {
        console.error('Erro ao carregar estatísticas:', error);
    }
}

// Iniciar pesquisa
function iniciarPesquisa() {
    currentQuestion = 0;
    respostas = {};
    showSection('questionario');
    mostrarPergunta();
}

// Mostrar pergunta atual
function mostrarPergunta() {
    const totalPerguntas = perguntasDemograficas.length + perguntasEspecificas.length;
    const perguntaAtual = currentQuestion < perguntasDemograficas.length 
        ? perguntasDemograficas[currentQuestion]
        : perguntasEspecificas[currentQuestion - perguntasDemograficas.length];
    
    // Atualizar barra de progresso
    const progress = ((currentQuestion + 1) / totalPerguntas) * 100;
    document.getElementById('progressFill').style.width = progress + '%';
    document.getElementById('progressText').textContent = `${currentQuestion + 1} de ${totalPerguntas}`;
    
    // Renderizar pergunta
    const questionCard = document.getElementById('questionCard');
    questionCard.innerHTML = renderizarPergunta(perguntaAtual);
    
    // Configurar botões de navegação
    document.getElementById('voltarBtn').style.display = currentQuestion > 0 ? 'block' : 'none';
    
    const proximoBtn = document.getElementById('proximoBtn');
    if (currentQuestion === totalPerguntas - 1) {
        proximoBtn.innerHTML = '<i class="fas fa-check"></i> Finalizar';
    } else {
        proximoBtn.innerHTML = 'Próximo <i class="fas fa-arrow-right"></i>';
    }
}

// Renderizar pergunta
function renderizarPergunta(pergunta) {
    let html = `<h3 class="question-title">${pergunta.titulo}</h3>`;
    
    if (pergunta.tipo === 'radio') {
        html += '<div class="question-options">';
        pergunta.opcoes.forEach((opcao, index) => {
            const isSelected = respostas[pergunta.id] === opcao;
            html += `
                <div class="option ${isSelected ? 'selected' : ''}" onclick="selecionarOpcao('${pergunta.id}', '${opcao}')">
                    <input type="radio" name="${pergunta.id}" value="${opcao}" ${isSelected ? 'checked' : ''}>
                    <label>${opcao}</label>
                </div>
            `;
        });
        html += '</div>';
    } else if (pergunta.tipo === 'select') {
        html += '<div class="form-group">';
        html += `<select id="${pergunta.id}" onchange="selecionarSelect('${pergunta.id}')">`;
        html += '<option value="">Selecione uma opção</option>';
        pergunta.opcoes.forEach(opcao => {
            const value = typeof opcao === 'object' ? opcao.value : opcao;
            const text = typeof opcao === 'object' ? opcao.text : opcao;
            const isSelected = respostas[pergunta.id] == value;
            html += `<option value="${value}" ${isSelected ? 'selected' : ''}>${text}</option>`;
        });
        html += '</select>';
        html += '</div>';
    }
    
    return html;
}

// Selecionar opção de múltipla escolha
function selecionarOpcao(perguntaId, valor) {
    respostas[perguntaId] = valor;
    
    // Atualizar visual
    const options = document.querySelectorAll(`input[name="${perguntaId}"]`);
    options.forEach(option => {
        const optionDiv = option.closest('.option');
        if (option.value === valor) {
            option.checked = true;
            optionDiv.classList.add('selected');
        } else {
            option.checked = false;
            optionDiv.classList.remove('selected');
        }
    });
}

// Selecionar opção de select
function selecionarSelect(perguntaId) {
    const select = document.getElementById(perguntaId);
    respostas[perguntaId] = select.value;
}

// Próxima pergunta
async function proximaPergunta() {
    const totalDemograficas = perguntasDemograficas.length;
    const totalPerguntas = totalDemograficas + perguntasEspecificas.length;
    
    // Validar resposta atual
    const perguntaAtual = currentQuestion < totalDemograficas 
        ? perguntasDemograficas[currentQuestion]
        : perguntasEspecificas[currentQuestion - totalDemograficas];
    
    if (!respostas[perguntaAtual.id]) {
        showToast('Por favor, selecione uma resposta', 'error');
        return;
    }
    
    // Se acabou as perguntas demográficas e ainda não carregou as específicas
    if (currentQuestion === totalDemograficas - 1 && perguntasEspecificas.length === 0) {
        await carregarPerguntasEspecificas();
    }
    
    // Se é a última pergunta, finalizar
    if (currentQuestion === totalPerguntas - 1) {
        await finalizarPesquisa();
        return;
    }
    
    currentQuestion++;
    mostrarPergunta();
}

// Pergunta anterior
function perguntaAnterior() {
    if (currentQuestion > 0) {
        currentQuestion--;
        mostrarPergunta();
    }
}

// Carregar perguntas específicas baseadas na função
async function carregarPerguntasEspecificas() {
    const funcao = respostas.funcao_atual;
    let funcaoKey = '';
    
    if (funcao === 'Função Pedagógicas') {
        funcaoKey = 'pedagogica';
    } else if (funcao === 'Função de Gestão') {
        funcaoKey = 'gestao';
    } else if (funcao === 'Função técnica e de apoio') {
        funcaoKey = 'tecnica_apoio';
    }
    
    try {
        showLoading(true);
        const response = await fetch(`/api/pesquisa/perguntas/${funcaoKey}`);
        if (response.ok) {
            const perguntas = await response.json();
            perguntasEspecificas = perguntas.map(p => ({
                id: `especifica_${p.id}`,
                titulo: p.pergunta,
                tipo: 'radio',
                opcoes: p.opcoes
            }));
        }
    } catch (error) {
        console.error('Erro ao carregar perguntas específicas:', error);
        showToast('Erro ao carregar perguntas específicas', 'error');
    } finally {
        showLoading(false);
    }
}

// Finalizar pesquisa
async function finalizarPesquisa() {
    try {
        showLoading(true);
        
        // Separar respostas demográficas das específicas
        const respostasEspecificas = {};
        Object.keys(respostas).forEach(key => {
            if (key.startsWith('especifica_')) {
                respostasEspecificas[key] = respostas[key];
            }
        });
        
        const dadosEnvio = {
            genero: respostas.genero,
            faixa_etaria: respostas.faixa_etaria,
            escolaridade: respostas.escolaridade,
            tempo_atuacao: respostas.tempo_atuacao,
            funcao_atual: respostas.funcao_atual,
            instituicao_id: parseInt(respostas.instituicao_id),
            respostas_especificas: respostasEspecificas
        };
        
        const response = await fetch('/api/pesquisa/responder', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(dadosEnvio)
        });
        
        if (response.ok) {
            const resultado = await response.json();
            mostrarResultado(resultado.resultado);
            showSection('resultado');
        } else {
            const error = await response.json();
            showToast(error.error || 'Erro ao salvar resposta', 'error');
        }
    } catch (error) {
        console.error('Erro ao finalizar pesquisa:', error);
        showToast('Erro ao finalizar pesquisa', 'error');
    } finally {
        showLoading(false);
    }
}

// Mostrar resultado
function mostrarResultado(resultado) {
    const resultadoContent = document.getElementById('resultadoContent');
    
    let html = `
        <div class="resultado-perfil">
            <h3>Seu Perfil</h3>
            <p><strong>Gênero:</strong> ${resultado.perfil.genero}</p>
            <p><strong>Faixa Etária:</strong> ${resultado.perfil.faixa_etaria}</p>
            <p><strong>Escolaridade:</strong> ${resultado.perfil.escolaridade}</p>
            <p><strong>Tempo de Atuação:</strong> ${resultado.perfil.tempo_atuacao}</p>
            <p><strong>Função:</strong> ${resultado.perfil.funcao}</p>
            <p><strong>Instituição:</strong> ${resultado.instituicao}</p>
        </div>
        
        <div class="resultado-agradecimento">
            <p>${resultado.mensagem}</p>
            <p><small>Data da resposta: ${resultado.data_resposta}</small></p>
        </div>
    `;
    
    resultadoContent.innerHTML = html;
}

// Login
async function handleLogin(event) {
    event.preventDefault();
    
    const email = document.getElementById('email').value;
    const senha = document.getElementById('senha').value;
    
    try {
        showLoading(true);
        
        const response = await fetch('/api/auth/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email, senha })
        });
        
        if (response.ok) {
            const result = await response.json();
            usuarioLogado = result.usuario;
            showToast('Login realizado com sucesso!', 'success');
            await carregarDashboard();
            showSection('dashboard');
        } else {
            const error = await response.json();
            showToast(error.error || 'Erro no login', 'error');
        }
    } catch (error) {
        console.error('Erro no login:', error);
        showToast('Erro no login', 'error');
    } finally {
        showLoading(false);
    }
}

// Logout
async function handleLogout() {
    try {
        await fetch('/api/auth/logout', { method: 'POST' });
        usuarioLogado = null;
        showToast('Logout realizado com sucesso!', 'success');
        showSection('home');
    } catch (error) {
        console.error('Erro no logout:', error);
    }
}

// Carregar dashboard
async function carregarDashboard() {
    if (!usuarioLogado) return;
    
    try {
        showLoading(true);
        
        const dashboardTitle = document.getElementById('dashboardTitle');
        const dashboardContent = document.getElementById('dashboardContent');
        
        if (usuarioLogado.tipo_acesso === 'admin_municipal') {
            dashboardTitle.textContent = 'Dashboard Municipal';
            await carregarDashboardMunicipal(dashboardContent);
        } else if (usuarioLogado.tipo_acesso === 'gestor_instituicao') {
            dashboardTitle.textContent = `Dashboard - ${usuarioLogado.instituicao_nome}`;
            await carregarDashboardInstituicao(dashboardContent, usuarioLogado.instituicao_id);
        }
    } catch (error) {
        console.error('Erro ao carregar dashboard:', error);
        showToast('Erro ao carregar dashboard', 'error');
    } finally {
        showLoading(false);
    }
}

// Dashboard municipal
async function carregarDashboardMunicipal(container) {
    const response = await fetch('/api/pesquisa/estatisticas/geral');
    const stats = await response.json();
    
    let html = `
        <div class="stats-grid">
            <div class="stat-card">
                <i class="fas fa-users" style="color: #667eea;"></i>
                <span class="number">${stats.total_respostas}</span>
                <span class="label">Total de Respostas</span>
            </div>
        </div>
        
        <div class="dashboard-card">
            <h3>Distribuição por Gênero</h3>
            <div class="stats-list">
    `;
    
    Object.entries(stats.distribuicao_genero).forEach(([genero, count]) => {
        html += `<p>${genero}: ${count} respostas</p>`;
    });
    
    html += `
            </div>
        </div>
        
        <div class="dashboard-card">
            <h3>Distribuição por Função</h3>
            <div class="stats-list">
    `;
    
    Object.entries(stats.distribuicao_funcao).forEach(([funcao, count]) => {
        html += `<p>${funcao}: ${count} respostas</p>`;
    });
    
    html += `
            </div>
        </div>
        
        <div class="dashboard-card">
            <h3>Distribuição por Instituição</h3>
            <div class="stats-list">
    `;
    
    Object.entries(stats.distribuicao_instituicao).forEach(([instituicao, count]) => {
        html += `<p>${instituicao}: ${count} respostas</p>`;
    });
    
    html += '</div></div>';
    
    container.innerHTML = html;
}

// Dashboard instituição
async function carregarDashboardInstituicao(container, instituicaoId) {
    const response = await fetch(`/api/pesquisa/estatisticas/instituicao/${instituicaoId}`);
    const stats = await response.json();
    
    let html = `
        <div class="stats-grid">
            <div class="stat-card">
                <i class="fas fa-users" style="color: #667eea;"></i>
                <span class="number">${stats.total_respostas}</span>
                <span class="label">Total de Respostas</span>
            </div>
        </div>
        
        <div class="dashboard-card">
            <h3>Distribuição por Gênero</h3>
            <div class="stats-list">
    `;
    
    Object.entries(stats.distribuicao_genero).forEach(([genero, count]) => {
        html += `<p>${genero}: ${count} respostas</p>`;
    });
    
    html += `
            </div>
        </div>
        
        <div class="dashboard-card">
            <h3>Distribuição por Função</h3>
            <div class="stats-list">
    `;
    
    Object.entries(stats.distribuicao_funcao).forEach(([funcao, count]) => {
        html += `<p>${funcao}: ${count} respostas</p>`;
    });
    
    html += '</div></div>';
    
    container.innerHTML = html;
}

// Compartilhar resultado
function compartilharResultado() {
    if (navigator.share) {
        navigator.share({
            title: 'Pesquisa Bem-estar dos Trabalhadores da Educação',
            text: 'Participei da pesquisa sobre bem-estar dos trabalhadores da educação!',
            url: window.location.href
        });
    } else {
        // Fallback para navegadores que não suportam Web Share API
        const url = window.location.href;
        navigator.clipboard.writeText(url).then(() => {
            showToast('Link copiado para a área de transferência!', 'success');
        });
    }
}

// Utilitários
function showLoading(show) {
    const overlay = document.getElementById('loadingOverlay');
    if (show) {
        overlay.classList.add('active');
    } else {
        overlay.classList.remove('active');
    }
}

function showToast(message, type = 'info') {
    const container = document.getElementById('toastContainer');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.textContent = message;
    
    container.appendChild(toast);
    
    setTimeout(() => {
        toast.remove();
    }, 5000);
}

