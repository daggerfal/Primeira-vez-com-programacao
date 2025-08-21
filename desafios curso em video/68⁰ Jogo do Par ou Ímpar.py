# Faça um programa que jogue par ou ímpar com o computador.
# O jogo só será interrompido quando o jogador perder,
# mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.

from random import randint

cont = 0
computador = randint(0, 10)

print('-'*30)
print('VAMOS JOGAR PAR OU ÍMPAR')
print('-'*30)
while True:
    jogador = int(input('diga um valor: '))
    par_impar = ' '
    while par_impar not in 'PI':
        par_impar = str(input('Par ou Impar? [P/I] ')).strip().upper()[0]
    print('-'*30)
    if par_impar == 'P':
        par = (computador + jogador) % 2
        if par == 0:
            print(f'computador jogou {computador} e jogador jogou {jogador}, o resultado foi {computador + jogador} {'deu impar' if par == 0 else 'deu par'}, jogador Ganhou\nvamos jogar novamente...')
            cont += 1
        else:
            print(f'computador jogou {computador} e jogador jogou {jogador}, o resultado foi {computador + jogador} {'deu impar' if par == 1 else 'deu par'}, jogador perdeu')
            break

    if par_impar == 'I':
        impar = (computador + jogador) % 2
        if impar == 1:
            print(f'computador jogou {computador} e jogador jogou {jogador}, o resultado foi {computador + jogador} {'deu impar' if impar == 1 else 'deu par'}, jogador Ganhou\nvamos jogar novamente...')
            cont += 1
        else:
            print(f'computador jogou {computador} e jogador jogou {jogador}, o resultado foi {computador + jogador} {'deu impar' if impar == 0 else 'deu par'}, jogador perdeu')
            break

print(f'você ganhou {cont} vezes')
