# Crie um programa que vai ler vários números e colocar em uma lista.
# Depois disso, crie duas listas extras que vão conter apenas os
# valores pares e os valores ímpares digitados, respectivamente.
# Ao final, mostre o conteúdo das três listas geradas.

lista = []

while True:

    lista.append(int(input('digite seu número: ')))

    con = ' '
    while con not in 'SN':
        con = str(input('quer continuar [S/N]: ')).upper()[0].strip()
    if con == 'N':
        print('programa encerrado')
        break

par = lista[:]
impar = lista[:]
n_par = []
n_impar = []

for p in par:
    if p % 2 == 0: 
        n_par.append(p)

for i in impar:
    if i % 2 == 1:
        n_impar.append(i)

num_par_sem = list(set(n_par))
num_impar_sem = list(set(n_impar))
num_par_sem.sort()
num_impar_sem.sort()

print(lista)
print(f'os numeros pares que estatão em sua lista são os {num_par_sem}')
print(f'os numeros impares que estatão em sua lista são os {num_impar_sem}')

# ou

num = []
pares = []
impares = []

while True:

    num.append(int(input('digite seu número: ')))

    con = ' '
    while con not in 'SN':
        con = str(input('quer continuar [S/N]: ')).upper()[0].strip()
    if con == 'N':
        print('======= programa encerrado =======')
        break

for i, v in enumerate(num):
    if v % 2 == 0:
      pares.append(v)
    elif v % 2 == 1:
        impares.append(v)

print('='*40)
print(num)
print(f'os numeros pares que estatão em sua lista são os {pares}')
print(f'os numeros impares que estatão em sua lista são os {impares}')