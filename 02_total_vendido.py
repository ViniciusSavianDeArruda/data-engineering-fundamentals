# Escreva código que retorna o total vendido por cada corretor.
# Saída esperada:
#{"Ana": 1020000, "Bruno": 1230000, "Carla": 450000}

vendas = [
    {"corretor": "Ana",   "cidade": "Santa Maria", "valor": 350000},
    {"corretor": "Bruno", "cidade": "Porto Alegre", "valor": 720000},
    {"corretor": "Ana",   "cidade": "Santa Maria", "valor": 280000},
    {"corretor": "Carla", "cidade": "Porto Alegre", "valor": 450000},
    {"corretor": "Bruno", "cidade": "Santa Maria", "valor": 510000},
    {"corretor": "Ana",   "cidade": "Pelotas",     "valor": 390000},
]

totais = {} #dicionario vazio para armazenar os totais por corretor

for venda in vendas :
    corretor = venda["corretor"]
    valor = venda["valor"]

    if corretor in totais:
        totais[corretor] += valor # Se o corretor já existe, adiciona o valor
    else:
        totais[corretor] = valor # Se o corretor não existe, inicializa com o valor

print(totais)
