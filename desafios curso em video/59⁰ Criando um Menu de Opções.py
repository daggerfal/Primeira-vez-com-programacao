# Crie um programa que leia dois valores e mostre um menu na tela:
# [ 1 ] somar
# [ 2 ] multiplicar 
# [ 3 ] maior
# [ 4 ] novos números
# [ 5 ] sair do programa
# Seu programa deverá realizar a operação solicitada em cada caso. 

from time import sleep

num1 = int(input('escolha seu primeiro número: '))
num2 = int(input('escolha seu segundo número: '))
opcao = 0 # serve para armazenar a opção do usuario para utilizar o while

while opcao != 5: # faz o programa parar só quando o usuario digitar o número 5
    print('''-----------------------------
    [ 1 ] somar
    [ 2 ] multiplicar 
    [ 3 ] maior
    [ 4 ] novos números
    [ 5 ] sair do programa
-----------------------------''')
    opcao = int(input('coloque sua opção: ')) 

    if opcao == 1: # caso digite 1
        print(f'a soma entre o número {num1} e o número {num2} é {num1+num2}')

    elif opcao == 2: # caso digite 2
        print(f'a soma entre o número {num1} e o número {num2} é {num1*num2}')

    elif opcao == 3: # caso digite 3
        if num1 > num2:
            print(f'o número {num1} é maior que {num2}')
        elif num1 == num2:
            print('os números digitados são iguais')
        else:
            print(f'o número {num2} é maior que {num1}')

    elif opcao == 4: # caso digite 4
        num1 = int(input('digite seu novo número: '))
        num2 = int(input('digite seu novo número: '))
        print('trocando números...')
    
    else: # caso digite um número invalido
        print('sua ação é invalida.')

    sleep(4)