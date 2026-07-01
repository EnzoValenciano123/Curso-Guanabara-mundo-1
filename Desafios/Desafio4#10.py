print('Para viagens de ate 200km, custará R$0.50 por km')
print('E para viagens que passa de 200km, cada km custará R$0.45')
distancia = int(input('Quantos km terá essa viagem?: '))
if distancia >200:
    maior = distancia *0.45
    print(f'A sua viagem irá custar R${maior:.2f} pois passou de 200km')
else:
    menor = distancia *0.50
    print(f'Sua viagem irá custar R${menor:.2f} pois não passou de 200km')
