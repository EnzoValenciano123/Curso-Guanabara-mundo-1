frase = str(input('Digite uma frase qualquer: ')).strip()
print(f'Essa frase tem {frase.lower().count('a')} letras A')
print(f'O primeiro A aparce na posição {frase.find('a')}')
print(f'E a última vez que aparece é na posição {frase.rfind('a')}')