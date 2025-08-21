# Crie um programa que leia vários números inteiros pelo teclado.
# O programa só vai parar quando o usuário digitar o valor 999,
# que é a condição de parada. No final, mostre quantos números foram digitados
# e qual foi a soma entre eles (desconsiderando o flag).

n = soma = cont = 0
while n != 999:
    n = int(input('digite um número qualquer [digite 999 e pare o programa]'))
    soma += n
    cont += 1
print(f'você digitou {cont-1} números e a soma de todos eles foi de {soma-999}')

# ou

n = soma = cont = 0
while n != 999:
    n = int(input('digite um número qualquer [digite 999 e pare o programa] '))
    if n == 999:
        None
    else:
        soma += n
        cont += 1
print(f'você digitou {cont} números e a soma de todos eles foi de {soma}')

# ou

n = soma = cont = 0
n = int(input('digite um número qualquer [digite 999 e pare o programa]'))
while n != 999:
    soma += n
    cont += 1
    n = int(input('digite um número qualquer [digite 999 e pare o programa]'))
print(f'você digitou {cont} números e a soma de todos eles foi de {soma}')

# ou

soma = cont = 0
while True:
    n = int(input('digite um número [999 para parar] '))
    if n == 999:
        break
    soma += n
    cont += 1
    
print(f'a soma de todos os {cont} números, foi {soma}.')