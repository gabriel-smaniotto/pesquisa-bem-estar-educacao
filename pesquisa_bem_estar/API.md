# Documentação da API - Pesquisa Bem-estar dos Trabalhadores da Educação

Esta documentação descreve todos os endpoints disponíveis na API REST do sistema.

## 🔗 Base URL

```
http://localhost:5000/api
```

## 🔐 Autenticação

O sistema utiliza sessões Flask para autenticação. Após o login bem-sucedido, as requisições subsequentes incluem automaticamente as credenciais de sessão.

### Headers Necessários
```
Content-Type: application/json
```

## 📋 Endpoints

### 🏫 Instituições

#### Listar Todas as Instituições
```http
GET /pesquisa/instituicoes
```

**Resposta de Sucesso (200):**
```json
[
  {
    "id": 1,
    "nome": "Escola Municipal João Silva",
    "municipio": "São Paulo"
  },
  {
    "id": 2,
    "nome": "EMEF Maria Santos",
    "municipio": "São Paulo"
  }
]
```

---

### ❓ Perguntas

#### Obter Perguntas Específicas por Função
```http
GET /pesquisa/perguntas/{funcao}
```

**Parâmetros:**
- `funcao` (string): `pedagogica`, `gestao`, ou `tecnica_apoio`

**Resposta de Sucesso (200):**
```json
[
  {
    "id": 1,
    "pergunta": "Como você avalia sua carga de trabalho atual?",
    "tipo_resposta": "multipla_escolha",
    "opcoes": ["Muito baixa", "Baixa", "Adequada", "Alta", "Muito alta"],
    "ordem": 1
  }
]
```

**Resposta de Erro (500):**
```json
{
  "error": "Mensagem de erro"
}
```

---

### 📝 Respostas

#### Salvar Resposta do Questionário
```http
POST /pesquisa/responder
```

**Corpo da Requisição:**
```json
{
  "genero": "Feminino",
  "faixa_etaria": "26 a 35 anos",
  "escolaridade": "Graduação",
  "tempo_atuacao": "1 a 5 anos",
  "funcao_atual": "Função Pedagógicas",
  "instituicao_id": 1,
  "respostas_especificas": {
    "especifica_1": "Adequada",
    "especifica_2": "Frequentemente"
  }
}
```

**Resposta de Sucesso (200):**
```json
{
  "success": true,
  "resposta_id": 123,
  "resultado": {
    "perfil": {
      "genero": "Feminino",
      "faixa_etaria": "26 a 35 anos",
      "escolaridade": "Graduação",
      "tempo_atuacao": "1 a 5 anos",
      "funcao": "Função Pedagógicas"
    },
    "instituicao": "Escola Municipal João Silva",
    "data_resposta": "22/08/2024 15:30",
    "mensagem": "Obrigado por participar da pesquisa sobre bem-estar dos trabalhadores da educação!"
  }
}
```

**Resposta de Erro (400):**
```json
{
  "error": "Campo obrigatório: genero"
}
```

#### Obter Resultado Individual
```http
GET /pesquisa/resultado/{resposta_id}
```

**Parâmetros:**
- `resposta_id` (integer): ID da resposta

**Resposta de Sucesso (200):**
```json
{
  "perfil": {
    "genero": "Feminino",
    "faixa_etaria": "26 a 35 anos",
    "escolaridade": "Graduação",
    "tempo_atuacao": "1 a 5 anos",
    "funcao": "Função Pedagógicas"
  },
  "instituicao": "Escola Municipal João Silva",
  "data_resposta": "22/08/2024 15:30",
  "mensagem": "Obrigado por participar da pesquisa sobre bem-estar dos trabalhadores da educação!"
}
```

**Resposta de Erro (404):**
```json
{
  "error": "Resposta não encontrada"
}
```

---

### 📊 Estatísticas

#### Estatísticas Gerais (Admin Municipal)
```http
GET /pesquisa/estatisticas/geral
```

**Autenticação:** Requerida (Admin Municipal)

**Resposta de Sucesso (200):**
```json
{
  "total_respostas": 150,
  "distribuicao_genero": {
    "Feminino": 120,
    "Masculino": 25,
    "Outros": 3,
    "Prefiro não informar": 2
  },
  "distribuicao_funcao": {
    "Função Pedagógicas": 100,
    "Função de Gestão": 25,
    "Função técnica e de apoio": 25
  },
  "distribuicao_instituicao": {
    "Escola Municipal João Silva": 50,
    "EMEF Maria Santos": 40,
    "Creche Municipal Pequenos Passos": 35,
    "EMEI Jardim das Flores": 25
  }
}
```

#### Estatísticas por Instituição
```http
GET /pesquisa/estatisticas/instituicao/{instituicao_id}
```

**Parâmetros:**
- `instituicao_id` (integer): ID da instituição

**Autenticação:** Requerida (Gestor da Instituição ou Admin Municipal)

**Resposta de Sucesso (200):**
```json
{
  "instituicao": "Escola Municipal João Silva",
  "total_respostas": 50,
  "distribuicao_genero": {
    "Feminino": 40,
    "Masculino": 8,
    "Outros": 1,
    "Prefiro não informar": 1
  },
  "distribuicao_funcao": {
    "Função Pedagógicas": 35,
    "Função de Gestão": 5,
    "Função técnica e de apoio": 10
  }
}
```

**Resposta de Erro (404):**
```json
{
  "error": "Instituição não encontrada"
}
```

---

### 🔐 Autenticação

#### Login
```http
POST /auth/login
```

**Corpo da Requisição:**
```json
{
  "email": "admin@educacao.sp.gov.br",
  "senha": "admin123"
}
```

**Resposta de Sucesso (200):**
```json
{
  "success": true,
  "usuario": {
    "id": 1,
    "email": "admin@educacao.sp.gov.br",
    "tipo_acesso": "admin_municipal",
    "instituicao_id": null,
    "instituicao_nome": null
  }
}
```

**Resposta de Erro (401):**
```json
{
  "error": "Credenciais inválidas"
}
```

#### Logout
```http
POST /auth/logout
```

**Autenticação:** Requerida

**Resposta de Sucesso (200):**
```json
{
  "success": true,
  "message": "Logout realizado com sucesso"
}
```

#### Perfil do Usuário
```http
GET /auth/perfil
```

**Autenticação:** Requerida

**Resposta de Sucesso (200):**
```json
{
  "id": 1,
  "email": "admin@educacao.sp.gov.br",
  "tipo_acesso": "admin_municipal",
  "instituicao_id": null,
  "instituicao_nome": null
}
```

#### Criar Usuário (Desenvolvimento)
```http
POST /auth/criar_usuario
```

**Corpo da Requisição:**
```json
{
  "email": "novo@gestor.com",
  "senha": "senha123",
  "tipo_acesso": "gestor_instituicao",
  "instituicao_id": 1
}
```

**Resposta de Sucesso (200):**
```json
{
  "success": true,
  "message": "Usuário criado com sucesso",
  "usuario_id": 4
}
```

---

## 🔒 Controle de Acesso

### Níveis de Acesso

#### 1. Público
- `GET /pesquisa/instituicoes`
- `GET /pesquisa/perguntas/{funcao}`
- `POST /pesquisa/responder`
- `GET /pesquisa/resultado/{id}`

#### 2. Gestor de Instituição
- Todos os endpoints públicos
- `GET /pesquisa/estatisticas/instituicao/{id}` (apenas sua instituição)
- Endpoints de autenticação

#### 3. Administrador Municipal
- Todos os endpoints
- `GET /pesquisa/estatisticas/geral`
- `GET /pesquisa/estatisticas/instituicao/{id}` (qualquer instituição)

### Headers de Autenticação

As sessões são gerenciadas automaticamente pelo Flask. Após o login, o cookie de sessão é incluído automaticamente nas requisições.

---

## 📋 Códigos de Status HTTP

| Código | Descrição |
|--------|-----------|
| 200 | Sucesso |
| 400 | Requisição inválida |
| 401 | Não autenticado |
| 403 | Acesso negado |
| 404 | Recurso não encontrado |
| 500 | Erro interno do servidor |

---

## 🧪 Exemplos de Uso

### JavaScript (Frontend)

```javascript
// Login
const login = async (email, senha) => {
  const response = await fetch('/api/auth/login', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ email, senha })
  });
  
  return await response.json();
};

// Salvar resposta
const salvarResposta = async (dados) => {
  const response = await fetch('/api/pesquisa/responder', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(dados)
  });
  
  return await response.json();
};

// Obter estatísticas
const obterEstatisticas = async () => {
  const response = await fetch('/api/pesquisa/estatisticas/geral');
  return await response.json();
};
```

### Python (Requests)

```python
import requests

# Base URL
BASE_URL = 'http://localhost:5000/api'

# Login
session = requests.Session()
login_data = {
    'email': 'admin@educacao.sp.gov.br',
    'senha': 'admin123'
}
response = session.post(f'{BASE_URL}/auth/login', json=login_data)
print(response.json())

# Obter estatísticas (com sessão autenticada)
stats = session.get(f'{BASE_URL}/pesquisa/estatisticas/geral')
print(stats.json())
```

### cURL

```bash
# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@educacao.sp.gov.br","senha":"admin123"}' \
  -c cookies.txt

# Obter estatísticas (usando cookies salvos)
curl -X GET http://localhost:5000/api/pesquisa/estatisticas/geral \
  -b cookies.txt
```

---

## 🐛 Tratamento de Erros

Todos os endpoints retornam erros no formato JSON:

```json
{
  "error": "Descrição do erro"
}
```

### Erros Comuns

- **400 Bad Request**: Dados de entrada inválidos
- **401 Unauthorized**: Login necessário
- **403 Forbidden**: Acesso negado para o nível de usuário
- **404 Not Found**: Recurso não encontrado
- **500 Internal Server Error**: Erro no servidor

---

## 📝 Notas de Desenvolvimento

- Todas as senhas são hasheadas usando Werkzeug
- As sessões expiram automaticamente após inatividade
- CORS está habilitado para desenvolvimento
- Logs detalhados estão disponíveis no console do servidor

