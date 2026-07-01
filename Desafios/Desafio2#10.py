print('Limite da via: 80km/h')
vel = int(input('Digite quantos km/h seu carro estava: '))
if vel > 80:
    excesso = vel - 80
    multa = excesso *7
    print(f'Você foi multado! passou {excesso}km/h permitido. A multa custará R${multa:.2f}')
else:
    print('Você estava na velocidade normal')