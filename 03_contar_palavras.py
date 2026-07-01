def contar_palavras(texto):
    palavras = texto.lower().split() #split separa o texto em palavras, lower() deixa todas as palavras em minusculo
    contagem = {} #adiciona dicionario vazio

    for palavra in palavras:
        if palavra in contagem:
            contagem[palavra] += 1 # Se a palavra já existe, adiciona 1
        else:
            contagem[palavra] = 1 # Se a palavra não existe, inicializa com 1
    return contagem

print(contar_palavras("casa azul casa verde casa"))
#return um dicionario de dados com cada palavra e quantas vezes ela aparece
