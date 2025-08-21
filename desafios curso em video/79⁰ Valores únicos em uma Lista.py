# Crie um programa onde o usuário possa digitar vários valores
# numéricos e cadastre-os em uma lista. Caso o número já exista
# lá dentro, ele não será adicionado. No final, serão exibidos
# todos os valores únicos digitados, em ordem crescente.

num = []

while True:

    num.append(int(input('coloque seu número: ')))
    
    con = ' '
    while con not in 'SN':
     con = str(input('quer continuar: [S/N]')).upper()[0].strip()
    if con == 'N':
        print('='*40)
        print(f'{'programa encerrado':^40}')
        print('='*40)
        break

num_sem = list(set(num))
num_sem.sort()
print(num_sem)

# ou

num = []

while True:
    n = (int(input('coloque seu número: ')))
    if n not in num:
        num.append(n)
        print('seu valor foi adcionado com sucesso')
    else:
       print('seu valor foi duplicado')

    con = ' '
    while con not in 'SN':
     con = str(input('quer continuar: [S/N] ')).upper()[0].strip()
    if con == 'N':
        print('='*40)
        print(f'{'programa encerrado':^40}')
        print('='*40)
        break

num.sort()
print(f'Sua lista foi: {num}')