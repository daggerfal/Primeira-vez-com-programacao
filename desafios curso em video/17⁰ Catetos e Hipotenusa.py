# faça um programa que leia o comprimento do cateto oposto
# e do cateto adjacente de um triangulo retangulo, 
# calcule e mostre o comprimento da hipotenusa.

from math import sqrt

co = float(input('digite o comprimento do cateto adjacente: '))
ca = float(input('digite o comprimento do cateto oposto: '))
hipotenusa = sqrt((pow(co, 2) + pow(ca, 2)))

print(f'a hipotenusa será de : {hipotenusa:.2f}')

#ou

cateto_oposto = float(input('digite o cateto oposto: '))
cateto_adjacente = float(input('digite o cateto adjacente: '))
hipo = ((cateto_oposto ** 2 + cateto_adjacente ** 2)**(1/2))
print(f'a hipotenusa será de : {hipo:.2f}')

#ou

from math import hypot
co = float(input('digite o comprimento do cateto adjacente: '))
ca = float(input('digite o comprimento do cateto oposto: '))
hipotenusa = hypot(co, ca)
print(f'a hipotenusa será de : {hipotenusa:.2f}')