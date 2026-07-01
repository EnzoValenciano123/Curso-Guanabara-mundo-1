import random

print('Vamos jogar Jokenpô!')

opcoes = ['pedra', 'papel', 'tesoura']

computador = random.choice(opcoes)

jogador = str(input('Escolha pedra, papel ou tesoura: ')).lower()

print(f'Computador escolheu: {computador}')
print(f'Você escolheu: {jogador}')

if jogador == computador:
    print('Empate!')
elif (
    jogador == 'pedra' and computador == 'tesoura' or
    jogador == 'papel' and computador == 'pedra' or
    jogador == 'tesoura' and computador == 'papel'
):
    print('Você venceu!')
elif jogador in opcoes:
    print('Computador venceu!')
else:
    print('Opção inválida')