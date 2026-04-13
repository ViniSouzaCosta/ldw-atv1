# ldw-atv1 Backend

Projeto backend em Flask para gerenciar Digimons, Tipos, Domadores e Evoluções.

## Estrutura do Projeto
- `apps/backend/src/app.py` - ponto de entrada da API
- `apps/backend/src/database.py` - configuração do banco com SQLAlchemy
- `apps/backend/src/routes/` - blueprints e endpoints
- `apps/backend/src/seed.py` - script de dados iniciais
- `apps/backend/.env.example` - modelo de variáveis de ambiente
- `docker-compose.yml` - backend + PostgreSQL

## Requisitos
- Python 3.14+
- Docker e Docker Compose
- uv instalado ou disponível localmente

---

## Como Rodar com Docker (recomendado)

Use `Docker Compose` para executar o backend com `uv` e PostgreSQL.

### 1. Entre na pasta do projeto
```cmd
git clone <URL_DO_REPOSITORIO>
cd ldw-atv1
```

### 2. Inicie os containers
```cmd
docker compose up -d --build
```

### 3. Verifique se o backend subiu
```cmd
docker compose ps
```

### 4. Rode o seed no backend
```cmd
docker compose exec backend uv run python src/seed.py
```

### 5. Acesse a API
- `http://localhost:5000/api/digimons/`
- `http://localhost:5000/apidocs/`

### 6. Pare os containers
```cmd
docker compose down
```

---

## Como Rodar Localmente com uv

Use esta opção apenas se o Docker/PostgreSQL não puder ser usado.

### 1. Crie e ative o virtualenv
```cmd
python -m venv .venv
.\.venv\Scripts\activate.bat
```

### 2. Instale as dependências
```cmd
cd apps/backend
python -m pip install uv
uv sync
```

### 3. Copie o template de ambiente
```cmd
copy .env.example .env
```

### 4. Atualize `apps/backend/.env`
Use PostgreSQL local se possível:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ldw_atv1
```

Ou SQLite fallback:
```env
DATABASE_URL=sqlite:///./database.db
```

### 5. Rode o seed
```cmd
uv run python src/seed.py
```

### 6. Inicie o backend com uv
```cmd
uv run flask --app src/app run
```

ou

```cmd
uv run python src/app.py
```

### 7. Abra a documentação
- `http://localhost:5000/apidocs/`

---

## Contingência Docker

Se o PostgreSQL não iniciar no Docker:
```cmd
docker compose logs db
docker compose logs backend
docker compose down -v
docker compose up -d --build
```

Se o backend não conectar ao DB:
```cmd
docker compose exec backend uv run python seed.py
```

---

## Conexão com HeidiSQL / pgAdmin

- Host: `127.0.0.1`
- Porta: `5432`
- Usuário: `postgres`
- Senha: `postgres`
- Banco: `ldw_atv1`

---

## Endpoints
- `http://localhost:5000/api/digimons/`
- `http://localhost:5000/api/tipos/`
- `http://localhost:5000/api/domadores/`
- `http://localhost:5000/api/evolucoes/`
- `http://localhost:5000/api/health`
