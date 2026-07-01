from datetime import datetime

maior = 0
menor = 0
ano_atual = datetime.now().year
for i in range(1,8):
    nascimento = int(input(f'Ano de nascimento da pessoa {i}: '))
    idade = ano_atual - nascimento
    if idade >= 18:
        maior += 1
    else:
        menor += 1
print(f'\nTotal de pessoas maiores de idade: {maior}')
print(f'Total de menores de idade: {menor}')