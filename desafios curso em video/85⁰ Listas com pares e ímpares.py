# Crie um programa onde o usuário possa digitar sete valores
# numéricos e cadastre-os em uma lista única que mantenha
# separados os valores pares e ímpares. No final, mostre
# os valores pares e ímpares em ordem crescente.

lista = list()
pares = list()
impares = list()

for c in range(7):
    lista.append(int(input(f'digite seu {c+1}⁰ número: ')))

for impar_par in lista:
    if impar_par % 2 == 0:
        pares.append(impar_par)
    else:
        impares.append(impar_par)

lista.clear()
pares.sort()
impares.sort()

lista.append(pares)
lista.append(impares)
print(lista)

# ou

num = [[], []]
valor = 0

for c in range(7):
    valor = (int(input(f'digite seu {c+1}⁰ número: ')))
    if valor % 2 == 0:
        num[0].append(valor)
    else:
        num[1].append(valor)

num[0].sort()
num[1].sort()
print('======== programa encerrado ========')
print(f'Os valores pares digitados foram: {num[0]}')
print(f'Os valores impares digitados foram: {num[1]}')