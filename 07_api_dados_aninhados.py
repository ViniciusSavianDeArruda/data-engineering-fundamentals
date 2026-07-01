# Exercicio 4 - Consumo de API + parsing de JSON aninhado
#
# Em APIs reais, os dados quase nunca vem "planos" - vem com objetos
# dentro de objetos. Aqui voce vai praticar isso.
#
# Endpoint: https://jsonplaceholder.typicode.com/users
# Cada usuario tem esse formato (resumido):
# {
#   "id": 1,
#   "name": "Leanne Graham",
#   "email": "...",
#   "address": {
#       "city": "Gwenborough",
#       "geo": {"lat": "-37.3159", "lng": "81.1496"}
#   },
#   "company": {"name": "Romaguera-Crevalcore", ...}
# }
#
# Tarefa: busque os usuarios e retorne uma lista de dicts simplificada,
# so com "nome", "cidade" e "empresa" (extraidos de dentro dos campos
# aninhados "address" e "company").
#
# Saida esperada (primeiro item, exemplo):
# {"nome": "Leanne Graham", "cidade": "Gwenborough", "empresa": "Romaguera-Crevalcore"}

import requests

URL = "https://jsonplaceholder.typicode.com/users"


def buscar_usuarios():
    # TODO: GET na URL e retorna o JSON (lista de dicts)
    pass


def simplificar_usuarios(usuarios):
    # TODO: para cada usuario, monte um novo dict so com nome, cidade e empresa
    # extraidos dos campos aninhados. Retorne a lista de dicts simplificados.
    pass


if __name__ == "__main__":
    usuarios = buscar_usuarios()
    simplificados = simplificar_usuarios(usuarios)
    for u in simplificados:
        print(u)
