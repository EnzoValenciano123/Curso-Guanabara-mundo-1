reta1 = int(input('Digite o comprimento da primeira reta: '))
reta2 = int(input('Digite o comprimento da segunda: '))
reta3 = int(input('Digite da terceira: '))
if reta1 < reta2 + reta3 and reta2 < reta1 + reta3 and reta3 < reta1 + reta2:
    print('Da pra fazer um triângulo com essas retas')
    if reta1 == reta2 == reta3:
     print('Triângulo EQUILÁTERO')
    elif reta1 == reta2 or reta1 == reta3 or reta2 == reta3:
     print('Triângulo ISÓSCELES')
    else:
     print('Triângulo ESCALENO')

else:
    print('Não da para formar um triângulo com essas retas')