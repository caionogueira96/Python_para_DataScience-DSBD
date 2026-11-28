#Digitar senha e se for correta exibe acesso permitido
while True: #loop infinito que continua até que a senha correta seja digitada
    senha = input("Digite a senha:  ") #Solicita ao usuário que difite a senha e armazena na iarável 'senha' 

    if senha == "1234" : #Verificar se a senha digitada é igual a "1234" 
        print("Acesso permitido!") 
        break # Encerra o loop se a senha estiver correta 

    print("Senha incorreta!") #Exibe a mensagem de senha incorreta se a senha digitada não for igual a "1234"

    