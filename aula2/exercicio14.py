#Dê 10% de desconto quando a compra for superior a R$ 500 ou o cliente for VIP
compra = float(input('Valor da compra: R$ ').replace(",","."))
vip = input('O cliente é VIP? (s/n) ').lower()

if compra > 500 or vip == "s" : print (f'Cliente com 10% de desconto. Valor a pagar: R$ {compra * 0.9:.2f}')
else : print (f'Sem desconto. Valor a pagar: R$ {compra:.2f}')
