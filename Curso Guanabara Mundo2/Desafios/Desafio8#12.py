peso = float(input('Qual é seu peso?: '))
altura = float(input('Qual é a sua altura?: '))

imc = peso/(altura * altura)
print(f'Seu imc é: {imc:.2f}')
if imc < 18.5:
    print('Você está abaixo do peso ideal!')
elif imc < 25:
    print('Você está no peso idea!')
elif imc < 30:
    print('Você está com sobrepeso!')
elif imc < 40:
    print('Você está com obesidade!')
else:
    print('Você está com obesidade morbida!')