# Aula 3 - Exemplo estrutura de repetição for

# inicializa a variável soma com o valor 0 
soma = 0 

for i in range(5): 
    #Solicita ao usuário que digite a temperatura
    temperatura = float(input(f'Temperatura {i+1}:'))
    soma += temperatura
    # soma = soma + temperatura 
# Calcular média das temperaturas (fora do loop)
media = soma / 5 

print(f'Temperatura média: {media:.2f}°C')
