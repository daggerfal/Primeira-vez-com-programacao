# desenvolva um programa que leia o comprimento
# de três retas e diga ao usuário se elas podem
# formar um triangulo

l1 = float(input('digite seu 1⁰ lado: '))
l2 = float(input('digite seu 2⁰ lado: '))
l3 = float(input('digite seu 3⁰ lado: '))

if l1 + l2 > l3 and l1 + l3 > l2 and l2 + l3 > l1:
    print('esses lados podem formar um triungulo')
else:
    print('esses lados não podem formar um triangulo')