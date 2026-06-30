# Ordinarium - API de Orações e Exame de Consciência

Este projeto é um microsserviço de backend desenvolvido com **FastAPI** que disponibiliza uma API REST contendo as principais orações tradicionais da Igreja Católica e um Exame de Consciência estruturado por categorias de virtudes e mandamentos.

Os dados são carregados a partir de arquivos JSON locais no momento de inicialização da API e mantidos em memória RAM, dispensando conexões com banco de dados externo e garantindo altíssima performance.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.13+**
- **FastAPI**
- **Pydantic v2** (Validação e tipagem de modelos)
- **Uvicorn** (Servidor de aplicação ASGI)

---

## 📂 Estrutura do Projeto

```text
apps/prayers/
├── api/
│   ├── __init__.py
│   ├── examination_router.py   # Endpoints de Exame de Consciência
│   └── prayers_router.py       # Endpoints de Orações
├── core/
│   ├── __init__.py
│   └── config.py               # Configurações globais e caminhos
├── data/
│   ├── examination_of_conscience.json # Perguntas estruturadas
│   └── prayers.json            # Base de dados de orações em JSON
├── models/
│   ├── __init__.py
│   └── schemas.py              # Definições de modelos do Pydantic
├── services/
│   ├── __init__.py
│   └── data_service.py         # Lógica em memória (filtros, busca)
├── main.py                     # Arquivo de entrada da aplicação
├── requirements.txt            # Dependências do projeto
└── README.md                   # Instruções de instalação e uso
```

---

## 🚀 Instalação e Execução

### 1. Criar ambiente virtual
A partir do diretório `apps/prayers`, crie e ative um ambiente virtual:

```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar no Linux/macOS
source .venv/bin/activate

# Ativar no Windows (Prompt de Comando)
.venv\Scripts\activate.bat
```

### 2. Instalar as dependências
Instale os pacotes necessários especificados no `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 3. Rodar a aplicação
Inicie o servidor de desenvolvimento com o Uvicorn:

```bash
# Utilizando o script main.py
python main.py

# Ou chamando o uvicorn diretamente
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
A API estará disponível em `http://localhost:8000`.

---

## 📖 Documentação Automática

FastAPI gera documentação interativa automaticamente. Você pode testar todas as rotas diretamente do navegador nos caminhos:
- **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 📡 Exemplos de Chamadas e Respostas JSON

### 1. Verificar integridade da API (`GET /api/v1/health`)
**Chamada:**
```bash
curl -X GET http://localhost:8000/api/v1/health
```
**Resposta:**
```json
{
  "status": "healthy",
  "project": "Ordinarium Prayers API",
  "version": "1.0.0"
}
```

### 2. Listar orações (`GET /api/v1/prayers`)
Retorna a lista completa de orações. Suporta filtro por categoria através do parâmetro `category` (ex: `/api/v1/prayers?category=Orações Marianas`).

**Chamada:**
```bash
curl -X GET http://localhost:8000/api/v1/prayers
```
**Resposta (Exemplo resumido):**
```json
[
  {
    "id": 1,
    "slug": "sinal-da-cruz",
    "title": "Sinal da Cruz",
    "category": "Orações Fundamentais",
    "text": "Pelo sinal da Santa Cruz...",
    "source": "Tradição da Igreja",
    "language": "pt-BR"
  }
]
```

### 3. Buscar oração por slug (`GET /api/v1/prayers/{slug}`)
**Chamada:**
```bash
curl -X GET http://localhost:8000/api/v1/prayers/pai-nosso
```
**Resposta:**
```json
{
  "id": 2,
  "slug": "pai-nosso",
  "title": "Pai Nosso",
  "category": "Orações Fundamentais",
  "text": "Pai nosso que estais nos céus, santificado seja o vosso nome; venha a nós o vosso reino...",
  "source": "Mateus 6, 9-13 / Catecismo",
  "language": "pt-BR"
}
```

### 4. Pesquisar orações (`GET /api/v1/prayers/search?q={query}`)
Busca case-insensitive por título, texto ou categoria.

**Chamada:**
```bash
curl -X GET "http://localhost:8000/api/v1/prayers/search?q=espirito"
```
**Resposta (Exemplo):**
```json
[
  {
    "id": 8,
    "slug": "vinde-espirito-santo",
    "title": "Vinde Espírito Santo",
    "category": "Orações ao Espírito Santo",
    "text": "Vinde, Espírito Santo, enchei os corações...",
    "source": "Liturgia das Horas",
    "language": "pt-BR"
  }
]
```

### 5. Obter oração aleatória (`GET /api/v1/prayers/random`)
**Chamada:**
```bash
curl -X GET http://localhost:8000/api/v1/prayers/random
```

### 6. Listar categorias do exame de consciência (`GET /api/v1/examination/categories`)
**Chamada:**
```bash
curl -X GET http://localhost:8000/api/v1/examination/categories
```
**Resposta:**
```json
[
  "Introdução",
  "Amor a Deus",
  "Vida sacramental",
  "Família",
  "Trabalho",
  "Caridade",
  "Pureza",
  "Justiça",
  "Encerramento"
]
```

### 7. Obter perguntas de uma categoria (`GET /api/v1/examination/{category}`)
**Chamada:**
```bash
curl -X GET http://localhost:8000/api/v1/examination/Família
```
**Resposta:**
```json
{
  "category": "Família",
  "questions": [
    "Fui desobediente, desrespeitoso ou desatencioso com meus pais...",
    "Tenho sido paciente, amoroso e compreensivo com meu cônjuge...",
    "Sou negligente na educação cristã de meus filhos...",
    "Busco apoiar material, emocional e espiritualmente meus familiares em suas necessidades?"
  ]
}
```
