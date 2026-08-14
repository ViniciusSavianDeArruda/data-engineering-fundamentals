# Python Data Workflows

Exercícios práticos de Python aplicados a **manipulação de dados, consumo de APIs, SQL e pipelines de ETL** — construídos como estudo aprofundado de fundamentos de engenharia e análise de dados.

Anotações teóricas e explicações de cada conceito estão em [`NOTES.md`](./NOTES.md).

## 🎯 Foco

- Manipulação e agregação de dados com estruturas nativas do Python
- Consumo de APIs REST com `requests`
- Parsing de JSON (incluindo estruturas aninhadas)
- SQL relacional (consultas, joins, agregações) com `sqlite3`
- Construção de pipelines de ETL (Extract → Transform → Load)

## 🛠️ Tecnologias

- **Python 3.12+**
- `requests` — consumo de APIs
- `sqlite3` — banco de dados relacional (biblioteca padrão)

## 📁 Estrutura

| Arquivo | Tema | Status |
|---|---|---|
| `01_estatisticas_lista.py` | Listas, laços, acumuladores, par/ímpar | ✅ |
| `02_total_vendido.py` | Agregação manual (groupby simples) | ✅ |
| `03_contar_palavras.py` | Manipulação de strings, contagem com dicionário | ✅ |
| `04_join_manual.py` | Join manual entre listas de dicionários | ✅ |
| `05_agrupamento_avancado.py` | Agrupamento por chave composta + ranking | 🚧 |
| `06_consumo_api_basico.py` | Consumo de API pública com `requests` | 🚧 |
| `07_api_dados_aninhados.py` | Parsing de JSON aninhado | 🚧 |
| `08_sql_sqlite_basico.py` | SQL (SELECT, WHERE, JOIN, GROUP BY, HAVING) | 🚧 |
| `09_mini_etl.py` | Mini pipeline de ETL | 🚧 |

## 🚀 Como executar

```bash
py nome_do_arquivo.py
```

## 📚 Tópicos praticados

- Estruturas de controle, listas, dicionários e funções
- Manipulação e agregação de dados
- Consumo de APIs REST com `requests`
- SQL relacional (consultas, filtros, joins e agregações)
- Modelagem básica de banco relacional (tabelas, chaves, relacionamentos)
- Pipelines de ETL (Extract → Transform → Load)
