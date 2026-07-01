preço = float(input('Qual é o preço do produto?: R$'))

print('1. Á vista no dinheiro/cheque: 10% de desconto')
print('2. Á vista no cartão: 5% de desconto')
print('3. Em até 2x no cartão: preço normal')
print('4. Em até 3x ou mais no cartão: 20% de juros')

dinheiro = preço *0.90
cartao = preço *0.95
cartao3= preço *1.20 


pagamento = str(input('Qual sera a forma de pagamento? (Digite o número correspondente as informações passadas): '))
if pagamento not in ['1', '2', '3', '4']:
    print('Pagamento inválido!')
    exit()

if pagamento == '1':
    print(f'Você ganhou 10% de desconto, o produto ficou R${dinheiro:.2f}')
elif pagamento == '2':
    print(f'Você ganhou 5% de desconto, o produto ficou R${cartao:.2f}')
elif pagamento == '3':
    print(f'O produto terá o mesmo preço de R${preço:.2f}')
elif pagamento == '4':
    print(f'O produto irá custar R${cartao3:.2f} com os juros')