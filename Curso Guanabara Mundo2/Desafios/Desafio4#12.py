from datetime import date
atual = date.today().year
print('Sistema para alistamento ao serviço militar')
nascimento = int(input('Qual ano você nasceu?: '))
idade = atual - nascimento
print(f'Você tem {idade} anos')
if idade < 18:
    print(f'Falta {18 - idade} anos para você se alistar!')
elif idade == 18:
    print('Esta na hora de se alistar!')
elif idade > 18:
    print(f'Você esta atrasado {idade - 18} anos do alistamento!')