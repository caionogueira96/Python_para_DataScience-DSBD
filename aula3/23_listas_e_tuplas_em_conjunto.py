# Ex: Lista de tuplas com produtos, quantidade e preço
# A lista armazena o conjunto de vendas, que pode crescer ao longo do dia.
# Cada tupla representa um registro individual de venda, cujos campos não podem ser alterados diretamente.
vendas = [
    ("Notebook", 2, 3500.00),
    ("Mouse", 10, 150.00),
    ("Monitor", 3, 1200.00)
]

# Adicionar uma nova venda
vendas.append(("Teclado", 5, 250.00))

# Processar as vendas
for produto, quantidade, preco in vendas:
    total = quantidade * preco

    print(f"{produto}: R$ {total:.2f}")
