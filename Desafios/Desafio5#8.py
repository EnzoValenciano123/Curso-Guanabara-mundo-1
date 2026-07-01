import random
a = str(input('Primeiro aluno: '))
b = str(input('Segundo aluno: '))
c = str(input('Terceiro aluno: '))
d = str(input('Quarto aluno: '))
alunos = [a, b, c, d]
random.shuffle(alunos)
print(f'A ordem que foi sorteada desses alunos é: ')
print(alunos)
