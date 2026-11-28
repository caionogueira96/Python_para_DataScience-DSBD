# Ex 4: Adicionando, removendo e ordenando elementos da lista
# Principais métodos de listas:
#   append()  -> Adiciona um elemento
#   insert()  -> Insere em uma posição
#   remove()  -> Remove pelo valor
#   pop()     -> Remove pelo índice
#   sort()    -> Ordena os elementos
#   reverse() -> Inverte a ordem
#   clear()   -> Limpa a lista
#   count()   -> Conta ocorrências
#   index()   -> Localiza um elemento
vendas = [150, 280, 350, 120, 500] # cria a lista chamada vendas

vendas.append(600) # Adiciona o valor 600 ao final da lista
vendas.remove(120) # Remove o valor 120 da lista
vendas.sort() # Ordena a lista em ordem crescente

print(vendas) # Exibe a lista no terminal com os valores adicionados, removidos e ordenados
