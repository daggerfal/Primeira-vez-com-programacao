# Faça um programa que leia nome e peso de várias pessoas,
# guardando tudo em uma lista. No final, mostre:
# A) Quantas pessoas foram cadastradas.
# B) Uma listagem com as pessoas mais pesadas.
# C) Uma listagem com as pessoas mais leves.

maior_peso = 0
menor_peso = float('inf')
lista = list()
nome_peso = list()

while True:

    lista.append(str(input('Nome: ')))
    lista.append(float(input('Peso: ')))
    nome_peso.append(lista[:])
    lista.clear()

    con = ' '
    while con not in 'SN':
        con = str(input('quer continuar [S/N]? ')). upper()[0].strip()
    if con == 'N':
        break

for mais in nome_peso:
    if mais[1] > maior_peso:
        maior_peso = mais[1]

for menos in nome_peso:
    if menos[1] < menor_peso:
        menor_peso = menos[1]

print('============= programa encerrado ============='.title())
print(f'A quantidade de pessoas cadastradas foi de {len(nome_peso)}')
print(f'O maior peso é {maior_peso}KG.', end='')

for p in nome_peso:
    if p[1] == maior_peso:
        print(f'[{p[0]}]', end='')        


print(f'\nO mais leve tem {menor_peso}KG.', end='')
for p in nome_peso:
    if p[1] == menor_peso:
        print(f'[{p[0]}]', end='\n')


# ou

temp = []
princ = []
mai = men = 0

while True:
    temp.append(str(input('Nome: ')))
    temp.append(float(input('Peso: ')))
    if len(princ) == 0:
        mai = men = temp[1]
    else:
        if temp[1] > mai:
            mai = temp[1]
        if temp[1] < men:
            men = temp[1]
    princ.append(temp[:])
    temp.clear()
    resp = str(input('quer continuar [S/N]: '))
    if resp in 'Nn':
        break

print('============= programa encerrado ============='.title())
print(f'Ao todo, você cadastrou {len(princ)} Pessoas')
print(f'o maior peso foi de {mai}Kg.', end='')
for p in princ:
    if p[1] == mai:
        print(f'[{p[0]}] ', end='')
print(f'\nO menor peso foi de {men}Kg.', end='')
for p in princ:
    if p[1] == men:
        print(f'[{p[0]}]', end='')
print()