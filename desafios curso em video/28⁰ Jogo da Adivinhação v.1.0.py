# escreva um programa que faça o computador 'pensar'
# em um número inteiro entre 0 e 5 e peça para o usuário
# tentar adivinhar qual foi o número escolhido pelo computador.
# o programa tem que indicar se o usuario perdeu ou ganhou.

from random import randint
from time import sleep

print('-' * 70)
print('estou pensando em um número entre 0 e 5 quer tentar advinhar? S/N')
print('-' * 70)

resposta = input('') # esse input vai pegar a resposta do jogador entre s/n

if resposta.upper() == 'S': # aqui ele vai trasformar em maiúsculo para identificar qualquer tipo de s. minusculo ou maiúsculo
    print('-' * 20)
    print('>>> então vamos')
    print('-' * 20)
else:
    print('ok!')
    exit()

num_pensado = int(randint(0, 5)) # faz o computador "pensar" em um número aleatório entre 0 á 5

print('-' * 20)
num_jogador = int(input('escreva o número que você acha que é: ')) # jogador tenta advinhar o que o pc pensou
print('-' * 20)


print('PROCESSANDO!!')
sleep(2) # faz o computador esperar o tempo colocado entre os parenteses

if num_pensado == num_jogador:
    print(f'o numero que eu pensei foi {num_pensado}. ')
    print(f'e o que você escreveu foi {num_jogador}. Parabéns você ganhou!!')
else:
    print('>>> não foi dessa vez!')
    print(f'o numero que eu pensei foi {num_pensado}.')
    print(f'e o que você digitou foi {num_jogador}.')
