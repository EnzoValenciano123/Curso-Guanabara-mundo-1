print('Dê as informações necessárias para ver se você pode pegar um empréstimo')
casa = float(input('Qual é o preço da casa?: R$'))
salario = float(input('Qual é o seu salário? R$'))
anos = int(input('Em quantos anos vai pagar?: '))
prestacao = casa /(anos*12)
print(f'Para pagar uma casa de R${casa:.2f} em {anos}')
print(f'O valor da prestação sera de R${prestacao:.2f}')
if prestacao > salario *0.3:
    print('Empréstimo negado, pois a prestação mensal passa de 30% do seu salário')
else:
    print('Empréstimo aprovado!!')