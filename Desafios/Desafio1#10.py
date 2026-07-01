import random
print('Estou pensando em um número de 0 a 5... tente adivinhar!')
r = random.randint(0, 5)
num = int(input('Qual você acha que é?: '))
if num == r:
    print('Você acertou!!!')
else:
    print(f'Você errou, eu estava pensando no número {r}. Vamos fazer denovo!')
