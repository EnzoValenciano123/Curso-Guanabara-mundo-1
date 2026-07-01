print('Para salários superiores a R$1.250.00, terá aumento de 10%')
print('E para salários abaixo ou igual, será um aumento de 15%')
salario = float(input('Digite o seu salário: '))
if salario > 1250:
    superior = salario +(salario*10/100)
    print(f'O seu salário com o aumento de 10% ficou: R${superior:.2f}')
else:
    inferior = salario +(salario*15/100)
    print(f'O seu salário com o aumento de 15% ficou: R${inferior:.2f}')