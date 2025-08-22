# Pesquisa Bem-estar dos Trabalhadores da Educação

Sistema web completo para coleta e análise de dados sobre bem-estar dos profissionais da educação municipal, com questionário segmentado por função e três níveis de visualização de resultados.

## 🎯 Funcionalidades

### Questionário Inteligente
- **Perguntas demográficas**: Gênero, faixa etária, escolaridade, tempo de atuação
- **Segmentação automática**: Perguntas específicas baseadas na função do respondente
- **Interface responsiva**: Funciona em desktop e mobile
- **Barra de progresso**: Acompanhamento visual do progresso

### Sistema de Três Níveis de Acesso

#### 1. Usuário Individual
- Visualiza apenas seus próprios resultados
- Relatório personalizado com perfil demográfico
- Confirmação de participação

#### 2. Gestor de Instituição
- Acesso aos dados consolidados da sua escola/unidade
- Estatísticas por gênero e função
- Dashboard específico da instituição

#### 3. Administrador Municipal
- Visão completa de todas as respostas
- Relatórios segmentados por instituição
- Estatísticas gerais do município
- Dashboard administrativo completo

## 🛠️ Tecnologias Utilizadas

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Banco de Dados**: SQLite
- **Autenticação**: Flask Sessions com hash de senhas
- **Design**: CSS Grid/Flexbox, Font Awesome Icons
- **Responsividade**: Mobile-first design

## 📋 Pré-requisitos

- Python 3.11+
- pip (gerenciador de pacotes Python)
- Git (opcional, para clonagem)

## 🚀 Instalação e Configuração

### 1. Clone o repositório
```bash
git clone [URL_DO_SEU_REPOSITORIO]
cd pesquisa_bem_estar
```

### 2. Crie e ative o ambiente virtual
```bash
python -m venv venv

# No Windows
venv\Scripts\activate

# No Linux/Mac
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure o banco de dados inicial
```bash
python src/setup_inicial.py
```

### 5. Execute a aplicação
```bash
python src/main.py
```

A aplicação estará disponível em: `http://localhost:5000`

## 🔑 Credenciais de Teste

### Administrador Municipal
- **Email**: admin@educacao.sp.gov.br
- **Senha**: admin123
- **Acesso**: Todos os dados municipais

### Gestores de Instituição
- **Email**: gestor1@escola.edu.br
- **Senha**: gestor123
- **Acesso**: Dados da Escola Municipal João Silva

- **Email**: gestor2@escola.edu.br
- **Senha**: gestor123
- **Acesso**: Dados da EMEF Maria Santos

## 📁 Estrutura do Projeto

```
pesquisa_bem_estar/
├── src/
│   ├── models/
│   │   ├── pesquisa.py          # Modelos do banco de dados
│   │   └── user.py              # Modelo de usuário (template)
│   ├── routes/
│   │   ├── auth.py              # Rotas de autenticação
│   │   ├── pesquisa.py          # Rotas do questionário
│   │   └── user.py              # Rotas de usuário (template)
│   ├── static/
│   │   ├── index.html           # Interface principal
│   │   ├── style.css            # Estilos CSS
│   │   └── script.js            # JavaScript frontend
│   ├── database/
│   │   └── app.db               # Banco de dados SQLite
│   ├── main.py                  # Aplicação principal Flask
│   └── setup_inicial.py         # Script de configuração inicial
├── venv/                        # Ambiente virtual Python
├── requirements.txt             # Dependências Python
└── README.md                    # Este arquivo
```

## 🔧 Configuração Avançada

### Adicionando Novas Instituições
Edite o arquivo `src/setup_inicial.py` na função `criar_instituicoes()`:

```python
instituicoes = [
    {'nome': 'Nova Escola', 'municipio': 'Sua Cidade'},
    # ... outras instituições
]
```

### Adicionando Novos Usuários Administrativos
Edite o arquivo `src/setup_inicial.py` na função `criar_usuarios()`:

```python
usuarios = [
    {
        'email': 'novo@admin.com',
        'senha': 'senha123',
        'tipo_acesso': 'admin_municipal',  # ou 'gestor_instituicao'
        'instituicao_id': None  # ou ID da instituição para gestores
    }
]
```

### Personalizando Perguntas Específicas
As perguntas específicas por função podem ser editadas em `src/setup_inicial.py` na função `criar_perguntas_especificas()`.

## 📊 API Endpoints

### Questionário
- `GET /api/pesquisa/instituicoes` - Lista instituições
- `GET /api/pesquisa/perguntas/{funcao}` - Perguntas específicas por função
- `POST /api/pesquisa/responder` - Salva resposta do questionário
- `GET /api/pesquisa/resultado/{id}` - Resultado individual

### Estatísticas
- `GET /api/pesquisa/estatisticas/geral` - Estatísticas municipais
- `GET /api/pesquisa/estatisticas/instituicao/{id}` - Estatísticas por instituição

### Autenticação
- `POST /api/auth/login` - Login de usuários
- `POST /api/auth/logout` - Logout
- `GET /api/auth/perfil` - Perfil do usuário logado

## 🚀 Deploy em Produção

### Usando Heroku
1. Instale o Heroku CLI
2. Crie um novo app: `heroku create nome-do-app`
3. Configure as variáveis de ambiente
4. Deploy: `git push heroku main`

### Usando Railway
1. Conecte seu repositório GitHub ao Railway
2. Configure as variáveis de ambiente
3. Deploy automático

### Configurações de Produção
Para produção, altere em `src/main.py`:

```python
app.config['SECRET_KEY'] = 'sua-chave-secreta-super-segura'
# Use PostgreSQL ao invés de SQLite para produção
```

## 🔒 Segurança

- Senhas são hasheadas usando Werkzeug
- Sessões seguras com chave secreta
- Validação de entrada em todos os endpoints
- Controle de acesso baseado em roles
- CORS configurado para desenvolvimento

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📞 Suporte

Para dúvidas ou suporte:
- Abra uma issue no GitHub
- Entre em contato com a equipe de desenvolvimento

## 🎯 Roadmap

- [ ] Exportação de dados em Excel/CSV
- [ ] Gráficos e visualizações avançadas
- [ ] Sistema de notificações por email
- [ ] API REST completa
- [ ] Integração com sistemas externos
- [ ] Relatórios automatizados

---

Desenvolvido com ❤️ para melhorar o bem-estar dos trabalhadores da educação.

