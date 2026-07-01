import math
co = float(input('Digite o comprimento do cateto oposto: '))
ca = float(input('Digite o comprimento do cateto adjescente: '))
hip = math.hypot(co, ca)
print(f'A hipotenusa vai medir: {hip:.2f}')