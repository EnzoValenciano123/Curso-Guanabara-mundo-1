from datetime import date
atual = date.today().year
print('Informe a sua idade para saber em qual categria você se encaixa!')
nascimento = int(input('Em qual ano você nasceu?: '))
idade = atual - nascimento
print(f'O atleta tem {idade} anos')
if idade <= 9:
    print('Com essa idade você está na categoria MIRIM')
elif idade <= 14:
    print('Com essa idade você está na categoria INFANTIL')
elif idade <= 19:
    print('Com essa idade você está na categoria JUNIOR')
elif idade <= 20:
    print('Com essa idade você está na categoria SÊNIOR')
else:
    print('Você está na categoria MASTER')