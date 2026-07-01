soma_idade = 0
media_idade = 0
maior_idade_homem = 0
nome_velho = ''
tot_mulher20 = 0

for i in range(1,5):
    print(f'---- {i}ª PESSOA ----')
    nome = str(input(f'Nome: ')).strip()
    idade = int(input(f'Idade: '))
    sexo = str(input(f'Sexo [M/F]: ')).upper().strip()
    soma_idade += idade
    if i == 1 and sexo == 'M':
        maior_idade_homem = idade
        nome_velho = nome
    if sexo in 'M' and idade > maior_idade_homem:
        maior_idade_homem = idade
        nome_velho = nome
    if sexo == 'F' and idade < 20:
        tot_mulher20 += 1
media_idade = soma_idade / 4

print(f'A média de idade do grupo é de {media_idade} anos')
print(f'O homem mais velho tem {maior_idade_homem} anos e se chama {nome_velho}.')
print(f'Ao todo são {tot_mulher20} mulheres com menos de 20 anos.')