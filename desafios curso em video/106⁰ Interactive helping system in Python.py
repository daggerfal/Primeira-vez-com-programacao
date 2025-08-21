# Faça um mini-sistema que utilize o Interactive Help do Python.
# O usuário vai digitar o comando e o manual vai aparecer.
# Quando o usuário digitar a palavra ‘FIM’, o programa se encerrará.
# Importante: use cores.

def texto(msg):
    tam = len(msg)+5
    print('=' * tam)
    print(f'   {msg}')
    print('=' * tam)

str(texto('SISTEMAS DE AJUDA'))

a = ''
while a != 'fim':
    a = str(input('Tem duvida de qual função? ').strip())
    if a == 'fim' or a == 'FIM':
        print(str('Programa encerrado'))
        break
    help(a)
