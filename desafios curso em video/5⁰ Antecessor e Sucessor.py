# faça um programa que leia um número inteiro e mostre na tela seu sucessor e antercessor

n1 = int(input('escreva seu numero: '))
S = n1-1
s = n1+1

print('numero escrito: {0}, \n numero antecessor {1} \n numero sucessor {2}'.format(n1, S, s))

#ou

num1 = int(input('escreva seu numero: '))
anter = num1-1
sucer = num1+1

print(f'seu numero é {num1} \nseu antercessor {anter} \nseu sucessor é {sucer}')

#ou 

numero1 = int(input('escreva seu numero: '))

print('seu numero é', numero1, 'antecessor é', numero1-1, 'sucessor', numero1+1)