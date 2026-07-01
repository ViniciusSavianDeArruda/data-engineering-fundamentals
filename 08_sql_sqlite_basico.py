# Exercicio 5 - SQL basico (SELECT, WHERE, JOIN, GROUP BY) com sqlite3
#
# A vaga pede SQL: consultas, filtros, joins e agregacoes. sqlite3 é
# biblioteca padrao do Python (nao precisa instalar nada) e cria um banco
# relacional de verdade em memoria - perfeito pra treinar SQL puro.
#
# O banco ja vem criado e populado la embaixo (nao mexa nisso).
# Complete as 4 consultas SQL pedidas.
#
# Saida esperada de cada print (aproximada, conforme os dados abaixo):
# 1) [('Bruno', 720000), ...]  -> vendas com valor > 400000, ordenadas desc
# 2) [('Ana', 630000), ('Bruno', 1230000), ('Carla', 450000)] -> total por corretor (JOIN + GROUP BY)
# 3) [('Porto Alegre', 1170000)] -> so a cidade com maior total vendido (WHERE/ORDER BY/LIMIT)
# 4) [('Bruno',)] -> nome do(s) corretor(es) que tem mais de 1 venda (GROUP BY + HAVING)

import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("CREATE TABLE corretores (id INTEGER PRIMARY KEY, nome TEXT)")
cur.execute("""
    CREATE TABLE vendas (
        id INTEGER PRIMARY KEY,
        corretor_id INTEGER,
        cidade TEXT,
        valor INTEGER,
        FOREIGN KEY (corretor_id) REFERENCES corretores(id)
    )
""")

cur.executemany("INSERT INTO corretores (id, nome) VALUES (?, ?)", [
    (1, "Ana"), (2, "Bruno"), (3, "Carla"),
])

cur.executemany(
    "INSERT INTO vendas (corretor_id, cidade, valor) VALUES (?, ?, ?)",
    [
        (1, "Santa Maria", 350000),
        (2, "Porto Alegre", 720000),
        (1, "Santa Maria", 280000),
        (3, "Porto Alegre", 450000),
        (2, "Santa Maria", 510000),
        (1, "Pelotas", 390000),
    ],
)
conn.commit()

# 1) Selecione corretor_id e valor de todas as vendas com valor > 400000,
#    ordenadas por valor decrescente.
query1 = """
-- TODO: escreva o SELECT aqui
"""

# 2) Total vendido por corretor (nome), usando JOIN entre vendas e corretores.
query2 = """
-- TODO: escreva o SELECT aqui (JOIN + GROUP BY + SUM)
"""

# 3) Cidade com o maior total vendido (some os valores por cidade,
#    ordene decrescente e pegue so a primeira linha).
query3 = """
-- TODO: escreva o SELECT aqui (GROUP BY + ORDER BY + LIMIT)
"""

# 4) Nome dos corretores que tem MAIS DE UMA venda registrada.
query4 = """
-- TODO: escreva o SELECT aqui (JOIN + GROUP BY + HAVING)
"""

for i, query in enumerate([query1, query2, query3, query4], start=1):
    resultado = cur.execute(query).fetchall()
    print(f"{i})", resultado)

conn.close()
