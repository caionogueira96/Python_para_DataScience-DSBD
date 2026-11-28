#Solicitar a temperatura de 10 máquinas, contar quantas passaram de 80 °C e calcular a temperatura média
soma = 0
acima80 = 0
for i in range(1, 11) :
    temperatura = float(input(f'Temperatura da máquina {i} (°C): ').replace(",","."))
    soma = soma + temperatura
    if temperatura > 80 : acima80 = acima80 + 1
media = soma / 10
print (f'{acima80} máquina(s) passaram de 80 °C')
print (f'A temperatura média foi {media:.1f} °C')
