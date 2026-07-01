# Exercicio 3 - Consumo de API com requests
#
# A vaga pede "consumo de APIs". Aqui vamos usar a JSONPlaceholder,
# uma API publica gratuita e sem autenticacao, ótima pra treinar.
# Docs: https://jsonplaceholder.typicode.com/
#
# Instale a lib se precisar: py -m pip install requests
#
# Tarefa: busque a lista de posts em
#   https://jsonplaceholder.typicode.com/posts
# (é uma lista de dicts, cada um com "userId", "id", "title", "body")
# e conte quantos posts cada "userId" tem.
#
# Saida esperada (exemplo, sao 10 usuarios, 100 posts, 10 cada):
# {1: 10, 2: 10, 3: 10, ...}

import requests

URL = "https://jsonplaceholder.typicode.com/posts"


def buscar_posts():
    # TODO: faca um GET na URL, confira o status code (response.raise_for_status())
    # e retorne o JSON já convertido em lista de dicts (response.json())
    pass


def contar_posts_por_usuario(posts):
    # TODO: retorne um dict {userId: quantidade_de_posts}
    pass


if __name__ == "__main__":
    posts = buscar_posts()
    print(f"Total de posts: {len(posts)}")
    print(contar_posts_por_usuario(posts))
