categorias = ("sensores", "motores", "controladores", "inversores", "equipamentos")
print (categorias)
indice = int (input (f'Número da categoria:'))
if indice > 4: 
    print ("Não existe este índice nas categorias")
else: 
 print (f'O indice digitado corresponde a categoria {categorias[indice]}')

            