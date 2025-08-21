# refaça o desafio 35 dos triangulos, acresente o recurso de mostrar
# que tipo de triangulo será formado

l1 = float(input('digite o primeiro lado: '))
l2 = float(input('digite o segundo lado: '))
l3 = float(input('digite o terceiro lado: '))

if l1 + l2>l3 and l1 + l3 > l2 and l2 + l3 > l1: # identifica se um um triangulo
    print('seu triangulo e VÁLIDO')
    if  l1 == l2 == l3: # como esta identado para dentro de um if. se a primeira condição for valida executa essa também
        print('seu triangulo é equilatero')
    elif l1 == l2 or l1 == l3 or l2 ==l3 :
        print('seu triangulo é isósceles')
    else:
        print('seu tiangulo é escaleno')
else:
    print('essa porcaria nem um triangulo é')