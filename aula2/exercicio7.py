#Solicite dois números e uma operação matemática (+, -, * ou /) e apresente o resultado
numero1 = float(input('Digite o primeiro número: ').replace(",","."))
numero2 = float(input('Digite o segundo número: ').replace(",","."))
operacao = input('Qual operação (+, -, * ou /)? ')

if operacao == "+" : print (f'O resultado é {numero1 + numero2}')
elif operacao == "-" : print (f'O resultado é {numero1 - numero2}')
elif operacao == "*" : print (f'O resultado é {numero1 * numero2}')
elif operacao == "/" and numero2 == 0 : print ('Erro: não é possível dividir por zero')
elif operacao == "/" : print (f'O resultado é {numero1 / numero2}')
else : print ('Operação inválida')
