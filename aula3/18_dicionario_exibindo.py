# Ex 3 - Exibindo os elementos do dicionário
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

# Principais métodos de dicionários:
#   keys()   -> Retorna as chaves
#   values() -> Retorna os valores
#   items()  -> Retorna chaves e valores
#   get()    -> Consulta um valor pela chave
#   update() -> Atualiza informações
#   pop()    -> Remove uma chave
#   clear()  -> Limpa o dicionário

# Exibindo todos os elementos do dicionário
for chave, valor in produto.items():
    print(f"{chave}: {valor}")
