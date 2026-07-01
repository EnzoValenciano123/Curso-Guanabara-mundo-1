a1 = int(input('Digite o primeiro termo: '))
ra = int(input('Digite a razão: '))
decimo = a1 + (10-1)*ra
for i in range(a1, decimo + ra, ra):
    print(f'{i} ', end=',')
print('FIM!')