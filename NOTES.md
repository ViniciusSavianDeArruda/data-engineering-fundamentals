# Notas de estudo

Registro do que já pratiquei e entendi até agora, com teoria + onde
apliquei na prática dentro deste repositório.

## 1. Estruturas de controle e acumuladores

**Teoria:** um laço `for` percorre cada item de uma sequência (lista, string,
dicionário). Um padrão muito comum é a "variável acumuladora": criar uma
variável fora do loop (`total = 0`) e ir atualizando ela a cada iteração.
É a base de qualquer soma, contagem ou busca de máximo/mínimo feita na mão.

**Prática:** [01_estatisticas_lista.py](01_estatisticas_lista.py)
```python
total_num = 0
for num in numeros:
    total_num += num
```
Também usei o mesmo padrão pra achar o maior e o menor valor de uma lista
sem usar `max()`/`min()` prontos: inicializo a variável com o primeiro
elemento e vou comparando com `if num > maior_valor`.

**Operador módulo (`%`):** resto da divisão. `num % 2 == 0` verifica se um
número é par. Usei pra contar quantos números pares tinha na lista.

## 2. Listas de dicionários (o "formato de tabela" em Python)

**Teoria:** quando você tem várias linhas de dados com as mesmas colunas
(tipo uma tabela do banco), o jeito mais natural de representar isso em
Python é uma lista de dicionários — cada dicionário é uma "linha", cada
chave é uma "coluna". É assim que a maioria das APIs retorna dados também.

```python
vendas = [
    {"corretor": "Ana", "valor": 350000},
    {"corretor": "Bruno", "valor": 720000},
]
```

**Padrão de agregação (equivale a um `GROUP BY` de SQL):** criar um
dicionário vazio e, pra cada linha, checar se a chave de agrupamento já
existe — se sim, soma; se não, inicializa.

**Prática:** [02_total_vendido.py](02_total_vendido.py)
```python
totais = {}
for venda in vendas:
    corretor = venda["corretor"]
    valor = venda["valor"]
    if corretor in totais:
        totais[corretor] += valor
    else:
        totais[corretor] = valor
```

Uma forma mais enxuta do mesmo padrão é usar `dict.get(chave, default)`,
que evita o `if/else`:
```python
totais[corretor] = totais.get(corretor, 0) + valor
```
Usei essa versão em [04_join_manual.py](04_join_manual.py).

## 3. Manipulação de strings + dicionário de contagem

**Teoria:** `.lower()` deixa o texto em minúsculo (evita contar "Casa" e
"casa" como palavras diferentes) e `.split()` quebra uma string em lista
de palavras usando espaço como separador. Combinado com o mesmo padrão de
agregação da seção 2, dá pra contar a frequência de cada palavra num texto.

**Prática:** [03_contar_palavras.py](03_contar_palavras.py)
```python
def contar_palavras(texto):
    palavras = texto.lower().split()
    contagem = {}
    for palavra in palavras:
        contagem[palavra] = contagem.get(palavra, 1) if palavra in contagem else 1
    return contagem
```
(a versão que escrevi usa `if palavra in contagem` explícito, mas dá pra
simplificar com `.get()` como mostrado acima)

## 4. Join manual entre duas listas (lógica de banco relacional em Python)

**Teoria:** quando os dados estão espalhados em duas "tabelas" que se
relacionam por uma chave (ex: `vendas.corretor_id` aponta pra
`corretores.id`), reproduzir um `JOIN` de SQL em Python puro fica caro se
você procurar a linha correspondente com outro loop dentro do loop
(complexidade O(n×m)). O truque é converter a tabela menor num dicionário
`{chave: valor}` primeiro — isso vira uma busca O(1) — e só depois rodar
o loop principal.

**Prática:** [04_join_manual.py](04_join_manual.py)
```python
dados_corretores = {c["id"]: c["nome"] for c in corretores}  # dict comprehension
for venda in vendas:
    nome = dados_corretores.get(venda["corretor_id"])
```

**Dict comprehension:** `{chave: valor for item in lista}` é a forma
compacta de construir um dicionário a partir de uma lista, equivalente a
um loop com `dict[chave] = valor` dentro.

## 5. Em andamento / próximos conceitos

Esses ainda estão nos exercícios como TODO — vou completar essa seção
com exemplos reais assim que terminar cada um.

- **Chave composta em dict** (`(corretor, cidade)` como chave de um
  dicionário) — mesmo padrão de agregação da seção 2, só que agrupando
  por mais de uma coluna ao mesmo tempo. Base de qualquer relatório de BI
  com múltiplas dimensões.
- **`sorted(lista, key=..., reverse=True)`** — ordenar dados por um campo
  específico (ex: valor da venda) sem alterar a lista original.
- **Consumo de API com `requests`** — `requests.get(url)` faz uma
  requisição HTTP; `response.json()` converte a resposta em lista/dict
  Python; `response.raise_for_status()` garante que a requisição deu
  certo antes de seguir.
- **JSON aninhado** — objetos dentro de objetos (`usuario["address"]["city"]`).
  APIs reais quase sempre vêm assim, diferente dos dicts "achatados" dos
  exemplos manuais.
- **SQL com `sqlite3`** — banco relacional de verdade rodando local/em
  memória: `CREATE TABLE`, `INSERT`, e consultas com `SELECT`, `WHERE`,
  `JOIN`, `GROUP BY`, `HAVING`, `ORDER BY`, `LIMIT`.
- **ETL (Extract, Transform, Load)** — o padrão por trás de qualquer
  pipeline de dados: extrair de uma fonte (API, arquivo, outro banco),
  transformar/limpar/agregar em Python, e carregar num destino (banco,
  planilha, dashboard).
