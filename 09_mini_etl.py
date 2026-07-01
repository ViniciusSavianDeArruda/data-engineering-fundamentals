# Exercicio 6 - Mini pipeline de ETL (Extract, Transform, Load)
#
# Isso junta tudo que voce praticou: consumir API, transformar/agregar
# dados em Python e carregar num banco relacional. É exatamente o tipo
# de tarefa descrita na vaga ("apoiar o desenvolvimento de pipelines de ETL").
#
# EXTRACT: busque os posts em https://jsonplaceholder.typicode.com/posts
# TRANSFORM: para cada userId, calcule:
#            - quantidade de posts
#            - tamanho medio do titulo (numero de caracteres), arredondado
#              pra 1 casa decimal
# LOAD: crie uma tabela sqlite "resumo_usuarios" com colunas
#       (user_id INTEGER, qtd_posts INTEGER, media_tamanho_titulo REAL)
#       e insira os dados transformados.
#
# No final, faca um SELECT * ORDER BY qtd_posts DESC e imprima o resultado.

import sqlite3
import requests

URL = "https://jsonplaceholder.typicode.com/posts"


def extract():
    # TODO: GET na URL e retorna o JSON (lista de dicts)
    pass


def transform(posts):
    # TODO: retorne uma lista de tuplas (user_id, qtd_posts, media_tamanho_titulo)
    # Dica: primeiro agrupe os posts por userId (dict de listas),
    # depois calcule as metricas para cada grupo.
    pass


def load(dados_transformados):
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE resumo_usuarios (
            user_id INTEGER,
            qtd_posts INTEGER,
            media_tamanho_titulo REAL
        )
    """)
    # TODO: insira "dados_transformados" na tabela (cur.executemany)
    conn.commit()
    return conn


if __name__ == "__main__":
    posts = extract()
    resumo = transform(posts)
    conn = load(resumo)

    cur = conn.cursor()
    resultado = cur.execute(
        "SELECT * FROM resumo_usuarios ORDER BY qtd_posts DESC"
    ).fetchall()
    for linha in resultado:
        print(linha)

    conn.close()
