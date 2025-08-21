# Faça um programa que tenha uma função chamada contador(),
# que receba três parâmetros: início, fim e passo. Seu programa
# tem que realizar três contagens através da função criada:
# a) de 1 até 10, de 1 em 1
# b) de 10 até 0, de 2 em 2
# c) uma contagem personalizada

from time import sleep

def contador(inicio, fim, passo):
    if inicio > fim:
        print(f'Contando de {inicio} até {fim} de -{passo} em -{passo}')
    else:
        print(f'Contando de {inicio} até {fim} de {passo} em {passo}')
    
    if fim > inicio:
        for c in range(inicio, fim+1, passo):
            print(c, end=' > ', flush=True)
            sleep(0.5)
        print('Fim!')
    elif inicio > fim:
        for c in range(inicio, fim-1, -passo):
            print(c, end=' > ', flush=True)
            sleep(0.5)
        print('Fim!')


print('='*30)
print('Contagem de 1 até 10 de 1 em 1')
for c in range(1, 11):
    print(c, end=' > ', flush=True)
    sleep(0.5)
print('Fim!')
print('='*30)
print('Contagem de 10 até 0 indo de -2 em -2')
for c in range(10,-2,-2):
    print(c, end=' > ', flush=True)
    sleep(0.5)
print('Fim!')
print('Agora é sua vez de persolizar a contagem.')
i = int(input('Inicio: '))
f = int(input('Fim: '))
p = int(input('Passo: '))
contador(i, f, p)