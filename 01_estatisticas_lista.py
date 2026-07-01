numeros = [12, 7, 28, 3, 19, 42, 8, 15]
total_num = 0

for num in numeros:
    total_num += num
print(total_num)

# Media dos numeros = soma dos numeros / quantidade de numeros
media = total_num / len(numeros) # funcao len() retorna o tamanho da lista
print(media)

#maior valor
maior_valor = numeros[0] # inicializa com o primeiro elemento da lista
for num in numeros:
    if num > maior_valor:
        maior_valor = num
print(maior_valor)

#menor valor
menor_valor = numeros[0] # inicializa com o primeiro elemento da lista
for num in numeros:
    if num < menor_valor:
        menor_valor = num
print(menor_valor)

#quantidade de numeros pares
num_pares = 0
for num in numeros:
    if num % 2 == 0: # verifica se o numero é par
        num_pares += 1
print(num_pares)


