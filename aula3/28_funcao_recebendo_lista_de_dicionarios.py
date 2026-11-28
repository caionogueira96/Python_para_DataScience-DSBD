# Ex 5: Função recebendo lista de dicionários como parâmetro
# Cria a função calcular_faturamento() que recebe uma lista de dicionários como parâmetro
def calcular_faturamento(vendas):

    total = 0 # Inicializa a variável total com o valor 0
    # Laço de repetição para percorrer a lista de dicionários
    for venda in vendas:
        total += venda["quantidade"] * venda["preco"]

    return total

# cria a lista de dicionários chamada vendas com os produtos, quantidade e preço
vendas = [
    {"produto": "Sensor de temperatura", "quantidade": 10, "preco": 85.00},
    {"produto": "Sensor de vibração", "quantidade": 5, "preco": 250.00},

    {"produto": "CLP", "quantidade": 3, "preco": 1800.00},

    {"produto": "Motor elétrico", "quantidade": 4, "preco": 950.00},

    {"produto": "Inversor de frequência", "quantidade": 2, "preco": 1500.00}
]

resultado = calcular_faturamento(vendas)

print(f"Faturamento: R$ {resultado:.2f}")
