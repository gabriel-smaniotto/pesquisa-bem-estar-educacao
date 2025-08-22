# Guia de Instalação - Pesquisa Bem-estar dos Trabalhadores da Educação

Este guia fornece instruções detalhadas para instalar e configurar o sistema em diferentes ambientes.

## 📋 Requisitos do Sistema

### Requisitos Mínimos
- **Python**: 3.8 ou superior
- **RAM**: 512MB
- **Espaço em Disco**: 100MB
- **Sistema Operacional**: Windows 10+, macOS 10.14+, Ubuntu 18.04+

### Requisitos Recomendados
- **Python**: 3.11 ou superior
- **RAM**: 1GB
- **Espaço em Disco**: 500MB
- **Navegador**: Chrome 90+, Firefox 88+, Safari 14+

## 🔧 Instalação Local

### 1. Preparação do Ambiente

#### Windows
```cmd
# Instalar Python (se não estiver instalado)
# Baixe de: https://python.org/downloads/

# Verificar instalação
python --version
pip --version
```

#### macOS
```bash
# Usando Homebrew
brew install python

# Verificar instalação
python3 --version
pip3 --version
```

#### Ubuntu/Debian
```bash
# Atualizar sistema
sudo apt update

# Instalar Python e pip
sudo apt install python3 python3-pip python3-venv

# Verificar instalação
python3 --version
pip3 --version
```

### 2. Download do Projeto

#### Opção A: Git Clone (Recomendado)
```bash
git clone https://github.com/SEU_USUARIO/pesquisa-bem-estar.git
cd pesquisa-bem-estar
```

#### Opção B: Download ZIP
1. Baixe o arquivo ZIP do GitHub
2. Extraia para uma pasta de sua escolha
3. Navegue até a pasta no terminal

### 3. Configuração do Ambiente Virtual

#### Windows
```cmd
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
venv\Scripts\activate

# Verificar ativação (deve aparecer (venv) no prompt)
```

#### macOS/Linux
```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate

# Verificar ativação (deve aparecer (venv) no prompt)
```

### 4. Instalação das Dependências

```bash
# Com o ambiente virtual ativado
pip install -r requirements.txt
```

### 5. Configuração do Banco de Dados

```bash
# Executar script de configuração inicial
python src/setup_inicial.py
```

**Saída esperada:**
```
Instituições criadas com sucesso!
Usuários criados com sucesso!
Perguntas específicas criadas com sucesso!

=== Setup inicial concluído! ===
Usuários criados:
- Admin Municipal: admin@educacao.sp.gov.br / admin123
- Gestor 1: gestor1@escola.edu.br / gestor123
- Gestor 2: gestor2@escola.edu.br / gestor123
```

### 6. Executar a Aplicação

```bash
# Iniciar servidor de desenvolvimento
python src/main.py
```

**Saída esperada:**
```
 * Serving Flask app 'main'
 * Debug mode: on
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://[SEU_IP]:5000
```

### 7. Acessar a Aplicação

Abra seu navegador e acesse: `http://localhost:5000`

## 🚀 Deploy em Produção

### Heroku

#### 1. Preparação
```bash
# Instalar Heroku CLI
# Windows: https://devcenter.heroku.com/articles/heroku-cli
# macOS: brew tap heroku/brew && brew install heroku
# Ubuntu: sudo snap install --classic heroku

# Login no Heroku
heroku login
```

#### 2. Configuração
```bash
# Criar aplicação
heroku create nome-da-sua-app

# Configurar variáveis de ambiente
heroku config:set SECRET_KEY="sua-chave-secreta-super-segura"
heroku config:set FLASK_ENV="production"
```

#### 3. Deploy
```bash
# Adicionar arquivos ao Git
git add .
git commit -m "Deploy inicial"

# Deploy para Heroku
git push heroku main
```

### Railway

#### 1. Conectar Repositório
1. Acesse [railway.app](https://railway.app)
2. Conecte sua conta GitHub
3. Selecione o repositório do projeto

#### 2. Configurar Variáveis
- `SECRET_KEY`: sua-chave-secreta-super-segura
- `FLASK_ENV`: production

#### 3. Deploy Automático
O deploy acontece automaticamente a cada push no repositório.

### DigitalOcean App Platform

#### 1. Criar App
1. Acesse DigitalOcean App Platform
2. Conecte seu repositório GitHub
3. Configure as especificações

#### 2. Configurar Ambiente
```yaml
# app.yaml
name: pesquisa-bem-estar
services:
- name: web
  source_dir: /
  github:
    repo: seu-usuario/pesquisa-bem-estar
    branch: main
  run_command: python src/main.py
  environment_slug: python
  instance_count: 1
  instance_size_slug: basic-xxs
  envs:
  - key: SECRET_KEY
    value: sua-chave-secreta-super-segura
  - key: FLASK_ENV
    value: production
```

## 🔧 Configurações Avançadas

### Banco de Dados PostgreSQL (Produção)

#### 1. Instalar Dependências
```bash
pip install psycopg2-binary
```

#### 2. Configurar Conexão
```python
# src/main.py
import os

if os.environ.get('DATABASE_URL'):
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'app.db')}"
```

### Configuração de Email (Opcional)

#### 1. Instalar Dependências
```bash
pip install Flask-Mail
```

#### 2. Configurar SMTP
```python
# src/main.py
from flask_mail import Mail

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER')
app.config['MAIL_PASSWORD'] = os.environ.get('EMAIL_PASS')

mail = Mail(app)
```

### SSL/HTTPS (Produção)

#### Usando Let's Encrypt
```bash
# Instalar Certbot
sudo apt install certbot python3-certbot-nginx

# Obter certificado
sudo certbot --nginx -d seudominio.com
```

## 🐛 Solução de Problemas

### Erro: "Python não encontrado"
**Solução**: Instale Python 3.8+ do site oficial

### Erro: "pip não encontrado"
**Solução**: 
```bash
# Windows
python -m ensurepip --upgrade

# macOS/Linux
sudo apt install python3-pip
```

### Erro: "Permissão negada"
**Solução**: Use `sudo` no Linux/macOS ou execute como Administrador no Windows

### Erro: "Porta 5000 em uso"
**Solução**: 
```bash
# Encontrar processo usando a porta
lsof -i :5000

# Matar processo
kill -9 [PID]

# Ou usar porta diferente
export FLASK_RUN_PORT=8000
```

### Erro: "Banco de dados não encontrado"
**Solução**: Execute novamente o setup inicial
```bash
python src/setup_inicial.py
```

## 📞 Suporte

Se encontrar problemas durante a instalação:

1. Verifique se todos os requisitos estão instalados
2. Consulte a seção de solução de problemas
3. Abra uma issue no GitHub com:
   - Sistema operacional
   - Versão do Python
   - Mensagem de erro completa
   - Passos para reproduzir o problema

## 🔄 Atualizações

Para atualizar o sistema:

```bash
# Ativar ambiente virtual
source venv/bin/activate  # Linux/macOS
# ou
venv\Scripts\activate     # Windows

# Atualizar código
git pull origin main

# Atualizar dependências
pip install -r requirements.txt --upgrade

# Executar migrações (se houver)
python src/setup_inicial.py
```

