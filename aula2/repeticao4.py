#Solicitar as notas de 5 alunos e calcular a média da turma
soma = 0
for i in range(1, 6) :
    nota = float(input(f'Nota do {i}º aluno: ').replace(",","."))
    soma = soma + nota
media = soma / 5
print (f'A média da turma é {media:.2f}')
