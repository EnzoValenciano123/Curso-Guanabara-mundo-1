soma = 0
cont = 0
for i in range(1,7):
    num = int(input(f'Digite {i} valor: '))
    if num % 2 == 0:
        soma += num
        cont += 1 
print(f'Você escreveu {cont} números pares e a soma deles foi {soma}')
