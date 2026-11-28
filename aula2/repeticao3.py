#Solicitar 10 números e calcular a soma total
soma = 0
for i in range(1, 11) :
    numero = float(input(f'Digite o {i}º número: ').replace(",","."))
    soma = soma + numero
print (f'A soma total é {soma}')
