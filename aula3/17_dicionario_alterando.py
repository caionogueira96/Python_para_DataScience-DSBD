# Ex 2 - Alterando e adicionando elementos do dicionário
# Criando dicionários em Python
produto = {
    "codigo": 101,
    "nome": "Notebook",
    "preco": 3500.00,
    "estoque": 15
}

print(produto)

# Acessando elementos do dicionário
print(produto["nome"])
print(produto["preco"])
print(produto["estoque"])

# Alterando elementos do dicionário e adicionando informações

produto["preco"] = 3800.00

produto["categoria"] = "Informática"

print(produto)
