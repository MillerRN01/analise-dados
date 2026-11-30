# 3 - Analise de Dados

Plataforma de analise de dados com EDA automatica, visualizacoes, modelos de ML e relatorios, exposta via API e MCP.

## Objetivo de aprendizagem
Construir uma plataforma profissional de analise de dados em Python, com EDA automatizada, visualizacoes interativas, modelagem preditiva e exposicao via MCP para agentes.

## Stack principal
- Python 3.12+
- FastAPI (API)
- Pandas / NumPy / SciPy (analise)
- Statsmodels (testes estatisticos)
- Scikit-learn (ML)
- Matplotlib / Seaborn / Plotly (graficos)
- DuckDB (consultas SQL multi-fonte)
- Streamlit (dashboard)
- ChromaDB (RAG de documentos)
- MCP (Model Context Protocol) para agentes
- Uvicorn

## Agentes e MCPs recomendados (open source)
- devantage/mcp-pandas (profile, run pandas code, charts)
- ivinanil/eda-agent-mcp (EDA automatica via MCP)
- boyzhang666/data-analysis-mcp (correlacao, ADF, causalidade, previsao)
- AstyanM/mcp-data-science (102 ferramentas data science)
- jkelleman/ai-assisted-insights-agent (perguntas -> SQL + metricas)
- nothingbody/enterprise-data-analysis-skill (DuckDB + pandas + relatorio HTML/Word)
- stanveer/Autonomous-Data-Analysis-Agent (analise autonoma)
- business-science/ai-data-science-team (time de agentes + H2O + MLflow)
- xiaomaozjj666/data-analysis-agent (LangGraph Plan-and-Execute + MCP data plane)
- skills: python-testing-patterns, data-analysis, statistical-analysis

## APIs e funcoes principais
### API REST (FastAPI)
- POST /datasets/upload - upload de CSV/Excel/Parquet
- GET /datasets/{id}/profile - perfil do dataset
- GET /datasets/{id}/columns - colunas e tipos
- POST /datasets/{id}/clean - limpeza (missing, outliers, tipos)
- POST /datasets/{id}/analyze - analise estatistica completa
- POST /datasets/{id}/visualize - gerar grafico (bar, line, heatmap, scatter)
- POST /datasets/{id}/query - consulta SQL (DuckDB)
- POST /datasets/{id}/model - treinar modelo (regressao/classificacao/clustering)
- GET /datasets/{id}/report - relatorio (HTML/Markdown/PDF)
- POST /datasets/{id}/ask - pergunta em linguagem natural

### MCP (ferramentas expostas)
- read_metadata, interpret_column_data, run_pandas_code, generate_chart
- run_full_eda_pipeline, get_quick_stats
- correlation, stationarity_test, outlier_detection, causal_analysis
- time_series_forecast

### Funcoes de analise
- EDA: shape, dtypes, nulls, cardinalidade, distribuicoes
- Estatistica: media, mediana, desvio, skewness, kurtosis, correlacao
- Testes: Shapiro-Wilk, ADF, KPSS, Granger, Mann-Whitney, t-test
- Outliers: IQR, Z-score
- Modelos: regressao linear/logistica, random forest, kmeans, PCA
- Visualizacoes: histograma, boxplot, heatmap, scatter matrix, series temporais

## Estrutura de pastas
src/
  api/        # rotas FastAPI
  analysis/   # modulos de analise
  models/     # modelos ML
  viz/        # visualizacoes
  mcp/        # servidor MCP
  services/   # orquestracao
tests/
docs/
data/
config/
scripts/

## Como iniciar
1. Criar venv: python -m venv .venv
2. Ativar: .venv\Scripts\activate
3. Instalar: pip install -r requirements.txt
4. Rodar API: uvicorn src.api.main:app --reload
5. Rodar MCP: python -m src.mcp.server
6. Rodar dashboard: streamlit run src/dashboard.py
path: E:\Projetos\3 - Analise de Dados\README.md
## Seguranca
- Segredos via variaveis de ambiente (.env, nunca commitado).
- CORS configuravel via CORS_ORIGINS.
- API key opcional via header X-API-Key (API_KEY).
- Validacao de entrada com Pydantic.
- .gitignore exclui .env, venv, referencias e bancos locais.

## Links
- Repositorio: https://github.com/MillerRN01/analise-dados
- GitHub Pages: https://millerrn01.github.io/analise-dados/
