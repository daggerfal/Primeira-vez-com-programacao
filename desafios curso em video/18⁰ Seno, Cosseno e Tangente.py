# faça um programa que leia um ângulo e mostre o seno, cosseno e tangente desse

from math import sin, cos, tan, radians

angulo = float(input('digite o angulo desejado: '))
radiano = radians(angulo) # para o programa trasforamr o angulo digitado nos seus respectivos senos e cossenos. precisamos preimeiro trasformalos em radianos. com a função radians
seno = sin(radiano)
cosseno = cos(radiano)
tangente = tan(radiano)

print(f'seu angulo foi de: {angulo}.\no seno desse ângulo é: {seno:.2f}.\nseu cosseno é: {cosseno:.2f}.\ne a tangente é: {tangente:.2f}')