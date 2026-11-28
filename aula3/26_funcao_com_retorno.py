# Ex 3: Função com retorno em Python
# Diferença entre print e return:
#   print()  -> Exibe uma informação no terminal (comunicação)
#   return   -> Retorna uma informação, permite reutilizar o resultado (processamento)
def calcular_venda(quantidade, preco): # parâmetros quantidade e preço são passados para a função calcular_venda()
    total = quantidade * preco # calcula o total da venda multiplicando a quantidade pelo preço
    return total # retorna o valor total da venda para a função calcular_venda() e encerra a execução da função

resultado = calcular_venda(5, 150) # Chama a função calcular_venda() passando os parâmetros 5 e 150 para calcular
# o total da venda e armazena o resultado na variável resultado

print(f"Total: R$ {resultado:.2f}") # Exibe o total da venda no terminal com duas casas decimais
