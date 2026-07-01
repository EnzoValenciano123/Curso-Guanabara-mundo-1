nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
media = (nota1 + nota2)/2

print(f'A sua média é {media:.1f}')
if media < 5.0:
    print('Repetiu de ano seu bosta!')
elif media < 7.0:
    print('Você está de recuperação!')
else:
    print('Você está aprovado!')