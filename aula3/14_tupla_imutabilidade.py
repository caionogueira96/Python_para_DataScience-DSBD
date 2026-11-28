# Ex 3: Tuplas imutabilidade
# ATENÇÃO: este exemplo gera erro de propósito.
# Ao executar, aparece: TypeError: 'tuple' object does not support item assignment
produto = (101, "Notebook", 3500.00) # Cria a tupla chamada produto com três elementos: um inteiro, uma string e um float

produto[2] = 4000.00 # Tenta alterar o valor do terceiro elemento da tupla, mas isso não é permitido, pois tuplas são imutáveis
