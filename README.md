# 📝 Todo API

Micro-API RESTful de gerenciamento de tarefas desenvolvida com **FastAPI** e **SQLite**, com apoio de **IA Generativa** em todas as etapas do desenvolvimento.

> Projeto desenvolvido como mini-projeto da pós-graduação em IA Generativa e Software.

---

## 🚀 Tecnologias Utilizadas

| Tecnologia | Versão | Finalidade |
|---|---|---|
| Python | 3.11+ | Linguagem principal |
| FastAPI | 0.115.0 | Framework da API |
| SQLAlchemy | 2.0.35 | ORM para banco de dados |
| SQLite | — | Banco de dados (sem configuração) |
| Pydantic | 2.9.2 | Validação de dados |
| Uvicorn | 0.30.6 | Servidor ASGI |
| Pytest | 8.3.3 | Testes unitários |

---

## 📁 Estrutura do Projeto

```
todo-api/
├── app/
│   ├── __init__.py
│   ├── main.py        # Endpoints da API
│   ├── models.py      # Modelos do banco de dados
│   ├── schemas.py     # Schemas de validação
│   ├── database.py    # Configuração do banco
│   └── crud.py        # Operações CRUD
├── tests/
│   └── test_main.py   # Testes unitários
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Como Executar

### 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/todo-api.git
cd todo-api
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv venv

# Linux/macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Execute a API

```bash
uvicorn app.main:app --reload
```

A API estará disponível em: `http://localhost:8000`

Documentação interativa (Swagger): `http://localhost:8000/docs`

---

## 🔗 Endpoints

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/` | Mensagem de boas-vindas |
| `POST` | `/tasks` | Criar nova tarefa |
| `GET` | `/tasks` | Listar todas as tarefas |
| `GET` | `/tasks?completed=true` | Filtrar por status |
| `GET` | `/tasks/{id}` | Buscar tarefa por ID |
| `PUT` | `/tasks/{id}` | Atualizar tarefa |
| `DELETE` | `/tasks/{id}` | Remover tarefa |

### Exemplos de uso

**Criar tarefa:**
```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Estudar FastAPI", "description": "Unidade 2 do curso"}'
```

**Marcar como concluída:**
```bash
curl -X PUT http://localhost:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

**Listar apenas pendentes:**
```bash
curl http://localhost:8000/tasks?completed=false
```

---

## 🧪 Executar os Testes

```bash
pytest tests/ -v
```

---

## 🤖 Como a IA Generativa Apoiou o Desenvolvimento

A IA foi utilizada como par de programação em todas as etapas:

- **Arquitetura**: geração do diagrama de componentes e definição da estrutura de pastas
- **Modelos e Schemas**: criação dos modelos SQLAlchemy e schemas Pydantic com validações
- **Endpoints**: geração das rotas CRUD com tratamento de erros (404, 422)
- **Testes**: criação dos casos de teste cobrindo todos os endpoints e casos de borda
- **Documentação**: geração das docstrings e deste README

> Todas as sugestões da IA foram revisadas, testadas e validadas manualmente antes de serem incorporadas ao projeto.

---

## 📄 Licença

Este projeto está sob a licença MIT.
