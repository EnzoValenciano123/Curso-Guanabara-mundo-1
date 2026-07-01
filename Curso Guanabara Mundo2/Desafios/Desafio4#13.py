print('  ---TABUADA---  ')
num = int(input('Digite um número e veja a sua tabuada!: '))
for i in range(0,11):
    resultado = num * i
    print(f'{num} x {i} = {resultado}')