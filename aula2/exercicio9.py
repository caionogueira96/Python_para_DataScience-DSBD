#Identifique o nível de consumo energético de uma máquina
maquina = input('Nome da máquina: ')
potencia = float(input('Potência da máquina (kW): ').replace(",","."))
horas = float(input('Horas de funcionamento: ').replace(",","."))

consumo = potencia * horas

if consumo < 100 : print (f'A máquina {maquina} consumiu {consumo:.2f} kWh: Baixo consumo')
elif consumo < 300 : print (f'A máquina {maquina} consumiu {consumo:.2f} kWh: Consumo moderado')
else : print (f'A máquina {maquina} consumiu {consumo:.2f} kWh: Alto consumo')
