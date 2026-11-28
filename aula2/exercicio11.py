#Monitore a temperatura de uma máquina e determine o estado operacional
maquina = input('Nome da máquina: ')
temperatura = float(input('Temperatura atual (°C): ').replace(",","."))

if temperatura < 40 : print (f'{maquina}: Operação normal')
elif temperatura < 60 : print (f'{maquina}: Atenção')
elif temperatura <= 80 : print (f'{maquina}: Alerta de aquecimento')
else :
    print (f'{maquina}: Temperatura crítica')
    print ('ALERTA: verificar imediatamente a máquina!')
