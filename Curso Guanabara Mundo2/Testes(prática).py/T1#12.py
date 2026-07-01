nome = str(input('Qual é o seu nome?: ')).strip()
if nome == 'enzo':
    print('Que nome perfeito você tem!!!')
elif nome == 'pedro' or nome == 'maria' or nome == 'joao':
    print('Seu nome é bem ppopular aqui no Brasil.')
elif nome in 'ana claudia jessica':
    print('Então é uma moça')
else:
    print('Que nome ruim em')
print(f'Tenha um bom dia, {nome}!')