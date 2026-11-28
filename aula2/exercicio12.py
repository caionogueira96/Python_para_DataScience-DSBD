#Emita um alerta quando a temperatura passar de 80 °C ou a vibração passar de 15 mm/s
temperatura = float(input('Temperatura da máquina (°C): ').replace(",","."))
vibracao = float(input('Vibração da máquina (mm/s): ').replace(",","."))

if temperatura > 80 or vibracao > 15 : print ('ALERTA: temperatura ou vibração acima do limite!')
else : print ('Máquina operando dentro dos limites')
