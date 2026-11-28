# Ex 4: Funções para calcular total e média de vendas recebendo listas como parâmetro
def calcular_total(vendas): # cria a função calcular_total() que recebe uma lista de vendas como parâmetro
    return sum(vendas) # retorna a soma de todos os elementos da lista de vendas para a função calcular_total()
    # e encerra a execução da função

# Cria a função calcular_media() que recebe uma lista de vendas como parâmetro

def calcular_media(vendas): # cria a função calcular_media() que recebe uma lista de vendas como parâmetro
    return sum(vendas) / len(vendas) # retorna a soma de todos os elementos da lista de vendas dividida pela quantidade de elementos da lista


vendas = [150, 280, 350, 120, 500] # cria a lista chamada vendas com os valores das vendas

print(calcular_total(vendas)) # exibe o total das vendas no terminal
print(calcular_media(vendas)) # exibe a média das vendas no terminal
