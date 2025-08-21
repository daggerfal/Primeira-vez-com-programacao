# Melhore o jogo do DESAFIO 28 onde o computador vai “pensar” em um número entre 0 e 10.
# Só que agora o jogador vai tentar adivinhar até acertar,
# mostrando no final quantos palpites foram necessários para vencer.

from random import randint

quantidade = 0
numero_do_jogador = -1

quer = str(input('quer jogar um jogo? [S/N] ')).strip().upper()[0]
if quer == 'S':
    print('vou pensar em um número entre 1 e 10. se responder corretamente eu terminarei o programa.')
    numero_da_maquina = randint(0,10)
else:
    print('programa encessarado')
    exit()

while numero_do_jogador != numero_da_maquina:
    numero_do_jogador = int(input('digite seu número: '))
    quantidade += 1
    if numero_do_jogador < numero_da_maquina:
        print('quase... é um número maior')
    elif numero_do_jogador > numero_da_maquina:
        print('quase... é um número menor')
    

print(f'a quantidade de número que o jogador digitou foi de {quantidade} e o número acertado foi {numero_do_jogador}')

# ou

quantidade = 0
computador = randint(0, 10)
acerto = False

print('sou seu pc. é estou pensando em número entre 0 e 10')
print('será que você consegue adivinhar?')

while not acerto:
    jogador = int(input('coloque seu número: '))
    quantidade += 1
    if jogador == computador:
        acerto = True
    else:
        if jogador < computador:
         print('mais... o número é maior')
        if jogador > computador:
           print('menos... o número é menor')
print(f'você acertou com {quantidade} tentativas')