#Analise o desempenho mensal de um vendedor em relação à meta
vendedor = input('Nome do vendedor: ')
meta = float(input('Meta mensal: R$ ').replace(",","."))
vendido = float(input('Valor total vendido: R$ ').replace(",","."))

if meta <= 0 : print ('Erro: a meta precisa ser maior que zero')
elif vendido < 0 : print ('Erro: o valor vendido não pode ser negativo')
else :
    atingimento = vendido / meta * 100
    if atingimento < 80 : print (f'{vendedor} atingiu {atingimento:.1f}% da meta: Abaixo da meta')
    elif atingimento < 100 : print (f'{vendedor} atingiu {atingimento:.1f}% da meta: Próximo da meta')
    elif atingimento < 120 : print (f'{vendedor} atingiu {atingimento:.1f}% da meta: Meta atingida')
    else : print (f'{vendedor} atingiu {atingimento:.1f}% da meta: Meta superada')
