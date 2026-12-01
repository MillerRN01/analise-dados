# Analise de Dados

[![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Tests](https://img.shields.io/badge/tests-3%20passing-brightgreen)](#testes)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-online-blue)](https://millerrn01.github.io/analise-dados/)

Plataforma de **análise de dados** com upload de datasets, perfil estatístico, correlação e servidor MCP para agentes de IA.

## Funcionalidades
- Upload de CSV/Excel
- Perfil de dataset (shape, dtypes, nulls, amostra)
- Estatísticas descritivas
- Matriz de correlação
- Servidor MCP (FastMCP) para agentes
- Frontend responsivo (Tailwind) no GitHub Pages

## Stack
FastAPI, Pandas, NumPy, SciPy, Statsmodels, Scikit-learn, Plotly, DuckDB, FastMCP, pytest

## Arquitetura
```
src/
  api/        # rotas FastAPI (datasets)
  mcp/        # servidor MCP (FastMCP)
  analysis/   # módulos de análise (extensível)
  viz/        # visualizações (extensível)
tests/
docs/         # frontend (GitHub Pages)
data/         # datasets reais
```

## Como iniciar
```powershell
cd "E:\Projetos\3 - Analise de Dados"
python iniciar.py
```

## Endpoints principais
| Método | Rota | Descrição |
|---|---|---|
| GET | /health | Status |
| POST | /datasets/upload | Upload de arquivo |
| GET | /datasets/ | Listar datasets |
| GET | /datasets/{id}/profile | Perfil do dataset |
| GET | /datasets/{id}/describe | Estatísticas descritivas |
| GET | /datasets/{id}/correlation | Matriz de correlação |

## Testes
```powershell
.\.venv\Scripts\python.exe -m pytest -q
```
Resultado: 3 testes passando.

## Dados reais
- `data/supermarket_sales.csv` (vendas de supermercado)

## Agentes e MCPs recomendados
mcp-pandas, eda-agent-mcp, data-analysis-mcp, mcp-data-science, enterprise-data-analysis-skill, ai-data-science-team

## Segurança
- Segredos via `.env`
- CORS configurável
- API key opcional via `X-API-Key`
- Validação com Pydantic

## Links
- Repositório: https://github.com/MillerRN01/analise-dados
- GitHub Pages: https://millerrn01.github.io/analise-dados/

## Licença
MIT
path: E:\Projetos\3 - Analise de Dados\README.md
## Deploy (Docker)
`ash
docker build -t app .
docker run -p 8000:8000 app
`
Para GitHub Pages, o frontend esta em docs/ e consome a API via URL configuravel no topo da pagina.
