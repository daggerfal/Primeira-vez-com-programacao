# Crie um programa que tenha uma função fatorial() que receba dois parâmetros:
# o primeiro que indique o número a calcular e outro chamado show, que será um
# valor lógico (opcional) indicando se será mostrado ou não na tela o processo
# de cálculo do fatorial.

def fatorial(num=1, show=0):
    '''
    > A função fatorial é usada exclusivamente para fazer calculos de números fatoriais.
    O 1⁰ parametro num é para indicar o número que precisa se calculado.
    O 2⁰ parametro (Opcional) é para mostrar ou não o processo do fatorial.
    caso seja True, mostra o processo, caso seja false, mostra só o resultado.
    retorna o fatorial de um número N.
    '''
    if show == True:
        print(f'{num}!', end=' = ')
        c = num
        f = 1
        while c > 0:
            print(c, end=' ')
            print(' X ' if c > 1 else '=',end=' ')
            f *= c
            c -= 1
        print(f,end='')
        print()
    else:
        print(f'{num}! = ', end='')
        for c in range(1, num):
            num *= c
        print(num)

fatorial(2, 1)

help(fatorial)