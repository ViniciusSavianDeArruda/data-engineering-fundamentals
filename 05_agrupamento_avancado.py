# Exercicio 2 - Agrupamento por chave composta + ranking (top N)
#
# Isso e o que voce faz num dashboard de BI: agrupar por mais de uma
# dimensao (corretor + cidade) e depois ordenar pra achar os maiores.
#
# Parte A: calcule o total vendido por (corretor, cidade).
# Parte B: retorne as 3 vendas individuais de maior valor, ordenadas
#          da maior pra menor.
#
# Saida esperada (Parte A, a ordem das chaves pode variar):
# {("Ana", "Santa Maria"): 630000, ("Bruno", "Porto Alegre"): 720000,
#  ("Carla", "Porto Alegre"): 450000, ("Bruno", "Santa Maria"): 510000,
#  ("Ana", "Pelotas"): 390000}
#
# Saida esperada (Parte B):
# [720000, 510000, 450000]

vendas = [
    {"corretor": "Ana",   "cidade": "Santa Maria",  "valor": 350000},
    {"corretor": "Bruno", "cidade": "Porto Alegre",  "valor": 720000},
    {"corretor": "Ana",   "cidade": "Santa Maria",  "valor": 280000},
    {"corretor": "Carla", "cidade": "Porto Alegre",  "valor": 450000},
    {"corretor": "Bruno", "cidade": "Santa Maria",  "valor": 510000},
    {"corretor": "Ana",   "cidade": "Pelotas",       "valor": 390000},
]


def total_por_corretor_cidade(vendas):
    # TODO: retorne um dict com chave (corretor, cidade) e valor = soma
    pass


def top_n_vendas(vendas, n=3):
    # TODO: retorne uma lista com os "n" maiores valores de venda,
    # ordenados do maior pro menor.
    # Dica: veja a funcao sorted() com o parametro key= e reverse=True
    pass


if __name__ == "__main__":
    print(total_por_corretor_cidade(vendas))
    print(top_n_vendas(vendas, 3))
