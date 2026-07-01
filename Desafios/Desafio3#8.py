from math import radians, sin, cos, tan
angulo = float(input('Digite o valor do ângulo: '))
rad = radians (angulo)

cosseno = cos(rad)
seno = sin(rad)
tangente = tan(rad)
print (f'O cosseno do ângulo {angulo} é {cosseno:.2f}, o seno é {seno:.2f} e o tangente {tangente:.2f}')