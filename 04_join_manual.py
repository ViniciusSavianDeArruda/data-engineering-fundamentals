# Exercicio 1 - Join manual entre duas listas de dicionarios
#
# Esse exercicio simula um JOIN de SQL, mas feito em Python puro,
# sem pandas nem sqlite - so pra fixar a logica.

# Junte as duas listas abaixo usando "corretor_id" como chave e calcule
# o total vendido POR NOME do corretor (nao por id).
#
# Saida esperada:
# {"Ana": 630000, "Bruno": 1230000, "Carla": 450000}

corretores = [
    {"id": 1, "nome": "Ana"},
    {"id": 2, "nome": "Bruno"},
    {"id": 3, "nome": "Carla"},
]

vendas = [
    {"corretor_id": 1, "valor": 350000},
    {"corretor_id": 2, "valor": 720000},
    {"corretor_id": 1, "valor": 280000},
    {"corretor_id": 3, "valor": 450000},
    {"corretor_id": 2, "valor": 510000},
]

def total_por_corretor(corretores, vendas):
    # Cria um dicionario para mapear id do corretor para nome
    dados_corretores = {corretor["id"]: corretor["nome"] for corretor in corretores}
    total = {}
    for venda in vendas:
        corretor_nome = dados_corretores.get(venda["corretor_id"])
        if corretor_nome:
            total[corretor_nome] = total.get(corretor_nome, 0) + venda["valor"]

    return total

print(total_por_corretor(corretores, vendas))
