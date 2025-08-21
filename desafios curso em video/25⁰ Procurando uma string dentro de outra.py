# crie um programa que leia o nome de uma pessoa e diga se ela tem 'silva' no nome.

nome = input('digite seu nome: ')
talvez = 'SILVA' in nome.upper()

if talvez == True:
    print('seu nome tem Silva.')
else:
    print('seu nome não tem Silva.')