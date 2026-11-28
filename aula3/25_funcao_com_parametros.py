# Ex 2: Função com parâmetros em Python
def exibir_produto(nome, preco):
    print(f"Produto: {nome}") # Exibe o nome do produto no terminal
    print(f"Preço: R$ {preco:.2f}") # Exibe o preço do produto no terminal com duas casas decimais

exibir_produto("Notebook", 3500) # Chama a função exibir_produto() passando os parâmetros "Notebook" e 3500 para exibir o
# nome e o preço do produto no terminal
