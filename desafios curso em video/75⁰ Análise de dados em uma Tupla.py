# Desenvolva um programa que leia quatro valores
# pelo teclado e guarde-os em uma tupla. No final, mostre:

# A) Quantas vezes apareceu o valor 9.
# B) Em que posição foi digitado o primeiro valor 3.
# C) Quais foram os números pares.

num = (int(input('digite seu numero: ')),
       int(input('digite outro número: ')),
       int(input('digite mais um número: ')),
       int(input('digite uma ultima vez: ')))

if 9 in num:
    print(f'o nove apareceu um total de {num.count(9)} vezes')
else:
    print('o numero nove não aparece em sua tupla')

if 3 in num:
    print(f'o valor três apareceu na posição {num.index(3)+1}')
else:
    print(f'o valor três não aparece na sua tupla')
    
print('os números pares são: ', end='')
for n in num:
    if n % 2 == 0:
        print(n, end=' ')
print()
