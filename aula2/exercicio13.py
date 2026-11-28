#Permita o acesso apenas quando o usuário for "admin" e a senha for "1234"
usuario = input('Usuário: ')
senha = input('Senha: ')

if usuario == "admin" and senha == "1234" : print ('Acesso permitido')
else : print ('Acesso negado')
