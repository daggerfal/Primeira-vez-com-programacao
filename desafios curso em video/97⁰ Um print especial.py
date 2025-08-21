# Faça um programa que tenha uma função chamada escreva().
# que receba um texto qualquer como parâmetro e mostre uma mensagem com tamanho adaptável.
# Ex:
# escreva(‘Olá, Mundo!’)
# Saída:
# ~~~~~~~~~~~~~
#  Olá, Mundo!
# ~~~~~~~~~~~~~


def escreva(msg):
    for c in msg:
        print('=', end='')
    print()
    print(msg)
    for c in msg:
        print('=', end='')
    print()

# ou

def escreva(msg):
    tam = len(msg)+4
    print('=' * tam)
    print(f'  {msg}')
    print('=' * tam)
    

escreva('madrak delas só o osso segura cachorro')