# python-data-workflows

Exercícios práticos de Python cobrindo lógica de programação, manipulação
de dados, consumo de APIs, SQL e pipelines de ETL.

Anotações teóricas e explicações de cada conceito estão em [NOTES.md](NOTES.md).

## Requisitos

- Python 3.12+
- [requests](https://pypi.org/project/requests/) (`py -m pip install requests`)
- `sqlite3` (vem na biblioteca padrão do Python, não precisa instalar)

## Como rodar

```
py nome_do_arquivo.py
```

## Estrutura

| Arquivo | Tema | Status |
|---|---|---|
| [01_estatisticas_lista.py](01_estatisticas_lista.py) | Listas, laços, acumuladores, max/min manual, par/ímpar | Concluído |
| [02_total_vendido.py](02_total_vendido.py) | Lista de dicts, agregação manual (groupby simples) | Concluído |
| [03_contar_palavras.py](03_contar_palavras.py) | Manipulação de strings, contagem com dicionário | Concluído |
| [04_join_manual.py](04_join_manual.py) | Join manual entre duas listas de dicts | Concluído |
| [05_agrupamento_avancado.py](05_agrupamento_avancado.py) | Agrupamento por chave composta + ranking (top N) | Em andamento |
| [06_consumo_api_basico.py](06_consumo_api_basico.py) | Consumo de API pública com `requests` | Em andamento |
| [07_api_dados_aninhados.py](07_api_dados_aninhados.py) | Parsing de JSON aninhado | Em andamento |
| [08_sql_sqlite_basico.py](08_sql_sqlite_basico.py) | SQL básico (SELECT, WHERE, JOIN, GROUP BY, HAVING) com `sqlite3` | Em andamento |
| [09_mini_etl.py](09_mini_etl.py) | Mini pipeline de ETL (Extract, Transform, Load) | Em andamento |

## Tópicos praticados

- Estruturas de controle, listas, dicionários e funções
- Manipulação e agregação de dados
- Consumo de APIs com `requests`
- SQL básico (consultas, filtros, joins e agregações)
- Banco de dados relacional (tabelas, chaves, relacionamentos)
- Pipelines de ETL (Extract, Transform, Load)
