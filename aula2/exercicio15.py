#Exiba um alerta quando a temperatura passar de 35 °C e a umidade estiver abaixo de 30%
temperatura = float(input('Temperatura do ambiente (°C): ').replace(",","."))
umidade = float(input('Umidade do ambiente (%): ').replace(",","."))

if temperatura > 35 and umidade < 30 : print ('ALERTA: temperatura alta e umidade baixa!')
else : print ('Ambiente dentro das condições normais')
