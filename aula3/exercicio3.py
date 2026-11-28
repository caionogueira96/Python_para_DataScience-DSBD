vendas = []
meta = 500

for i in range(5):
    vendas.append(float(input(f"Valor da venda realizada {i + 1}: ")))

atingiram = []
nao_atingiram = []

for venda in vendas:
    if venda >= meta:
        atingiram.append(venda)
    else:
        nao_atingiram.append(venda)

qtd_atingiram = len(atingiram)
percentual = qtd_atingiram / len(vendas) * 100

print(f"Vendas que atingiram a meta: {atingiram}")
print(f"Vendas que não atingiram a meta: {nao_atingiram}")
print(f"Quantidade de vendas que atingiram a meta: {qtd_atingiram}")
print(f"Percentual de vendas que atingiram a meta: {percentual:.1f}%")