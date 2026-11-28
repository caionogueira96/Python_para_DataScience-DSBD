#Analise as vendas de imóveis de 2022 e 2023, calcule a variação percentual e sugira uma ação para a diretoria
vendas2022 = int(input('Quantidade de imóveis vendidos em 2022: '))
vendas2023 = int(input('Quantidade de imóveis vendidos em 2023: '))

variacao = (vendas2023 - vendas2022) / vendas2022 * 100
print (f'A variação das vendas foi de {variacao:.2f} %')

if variacao > 20 : print ('Sugestão: bonificação para o time de vendas')
elif variacao >= 2 : print ('Sugestão: pequena bonificação para o time de vendas')
elif variacao >= -10 : print ('Sugestão: planejamento de políticas de incentivo às vendas')
else : print ('Sugestão: corte de gastos')
