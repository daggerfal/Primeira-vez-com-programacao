# crie um programa que mostre na tela todos os númemos pares
# que estão no intervalo de 1 a 50.

for c in range(2,51, 2):
    print(f'o numero {c} é par')

#ou

print('Números Pares Entre 1 e 50')
for c in range(1, 51):
    if c % 2 == 0:
        print(c, end=' ')
print('\nFIM!!')

