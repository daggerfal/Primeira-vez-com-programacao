# faça um programa que leia um número inteiro e diga se ele é
# ou não um número primo.

num = int(input('digite um número: '))
tot = 0

for c in range(1, num+1): # faz uma range de 1 ate o numero digitado

    if num % c == 0: # verifica se o numero é divisivel por uma range de números
        tot += 1 # vai capturando os numeros que podem dividir o número solicitado.
        print('\33[34m', end=' ') # adiciona cor azul nos numeros que são divisiveis
    else:
        print('\033[31m', end=' ') # adiciona a cor vermelha nos numeros que não são divisiveis
    print(f'{c}',end='')

print(f'\n\033[mnumero {num} foi divisivel {tot} vezes') # volta a cor ao normal e informa a quantidade de vezes que o numero é divisivel

if tot == 2: # verifica se um número só é divisivel por dois numeros. caso sim, retorna que ele é um número primo.
    print('seu numero é primo')
else:
    print('seu numero não é primo')