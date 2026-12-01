# Análise de Dados

API e interface web para explorar datasets CSV e Excel. O projeto oferece perfilamento, estatísticas descritivas, correlação e ferramentas MCP com operações de análise predefinidas.

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
## Funcionalidades

- Upload de datasets `.csv`, `.xlsx` e `.xls`, com limite configurável.
- Perfil do dataset: dimensões, colunas, tipos, valores nulos e amostra.
- Estatísticas descritivas, contagem de nulos e correlação de colunas numéricas.
- API documentada pelo OpenAPI do FastAPI.
- Servidor MCP com metadados e operações permitidas (`describe`, `correlation`, `nulls` e `sample`), limitado ao diretório local `data/`.
- Interface estática adaptável para desktop e dispositivos móveis.

Uploads e datasets da API permanecem em memória no processo; eles são perdidos quando o serviço reinicia. O MCP lê arquivos existentes no diretório `data/`. Não envie dados sensíveis a uma instância pública.

## Tecnologias

Python, FastAPI, Pydantic, pandas, PyJWT, FastMCP, pytest e httpx.

## Estrutura

```text
.
├── config/             # configuração da aplicação
├── data/               # dataset de demonstração e arquivos locais
├── docs/               # interface estática
├── src/api/            # endpoints HTTP
├── src/mcp/            # ferramentas MCP
├── tests/              # testes de API e MCP
├── .env.example        # modelo de configuração local
└── render.yaml         # configuração de deploy no Render
```

## Requisitos

- Python 3.12 ou superior.
- Dependências listadas em `requirements.txt`.

## Configuração e execução local

No PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edite `.env` antes de iniciar. Defina `JWT_SECRET` como um valor aleatório exclusivo com pelo menos 32 caracteres e configure `ADMIN_USER` e uma `ADMIN_PASS` forte com pelo menos 12 caracteres. Os valores de exemplo são placeholders e a API recusa iniciar com eles.

```powershell
.\.venv\Scripts\python.exe -m uvicorn src.api.main:app --reload --port 8002
```

- API: <http://127.0.0.1:8002>
- OpenAPI: <http://127.0.0.1:8002/docs>
- Health check: <http://127.0.0.1:8002/health>
- Interface: abra `docs/index.html` no navegador e configure a URL da API, se necessário.

### Variáveis de ambiente principais

| Variável | Finalidade |
|---|---|
| `JWT_SECRET` | Chave exclusiva para assinar tokens; mínimo de 32 caracteres |
| `ADMIN_USER`, `ADMIN_PASS` | Credenciais usadas em `POST /auth/login` |
| `API_KEY` | Chave opcional para autenticação via `X-API-Key` |
| `CORS_ORIGINS` | Origens permitidas, separadas por vírgula |
| `ENVIRONMENT` | Use `production` no ambiente de produção |
| `MAX_UPLOAD_MB` | Limite de upload; padrão de 100 MB |

O endpoint de login retorna um token Bearer. As demais rotas protegidas exigem `Authorization: Bearer <token>` ou a chave configurada em `X-API-Key`. Em produção, configure origens CORS específicas; o serviço bloqueia o wildcard.

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/health` | Estado da API |
| `POST` | `/auth/login` | Obter token de acesso |
| `POST` | `/datasets/upload` | Enviar CSV ou arquivo Excel |
| `GET` | `/datasets/` | Listar datasets carregados |
| `POST` | `/datasets/load-example` | Carregar o dataset de demonstração |
| `GET` | `/datasets/{id}/profile` | Perfil e amostra |
| `GET` | `/datasets/{id}/describe` | Estatísticas descritivas |
| `GET` | `/datasets/{id}/correlation` | Correlação numérica |
| `GET` | `/datasets/{id}/nulls` | Contagem de valores nulos |

## Servidor MCP

O servidor lê apenas arquivos CSV/Excel existentes em `data/`. Ele não aceita nem executa código enviado pelo cliente.

```powershell
.\.venv\Scripts\python.exe -m src.mcp.server
```

As ferramentas `read_metadata` e `analyze_dataset` estão disponíveis no processo MCP. A segunda aceita apenas as operações `describe`, `correlation`, `nulls` e `sample`.

## Testes

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

## Deploy e links

- Repositório: <https://github.com/MillerRN01/analise-dados>
- Interface: <https://millerrn01.github.io/analise-dados/>
- API: configurada para deploy no Render por `render.yaml`.

O deploy de produção precisa de valores secretos gerados pelo provedor e de `CORS_ORIGINS` restrito à origem da interface.

## Licença

O repositório ainda não contém um arquivo de licença. Os termos de uso e redistribuição precisam ser definidos pelos mantenedores antes de declarar uma licença.
