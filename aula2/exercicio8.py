#Uma loja oferece descontos de acordo com o valor total da compra
cliente = input('Nome do cliente: ')
compra = float(input('Valor da compra: R$ ').replace(",","."))

if compra < 100 : desconto = 0
elif compra < 500 : desconto = 0.05
elif compra < 1000 : desconto = 0.10
else : desconto = 0.15

valor_final = compra - (compra * desconto)
print (f'{cliente}, sua compra de R$ {compra:.2f} teve {desconto*100:.0f}% de desconto. Valor a pagar: R$ {valor_final:.2f}')
