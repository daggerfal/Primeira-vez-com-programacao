# Reescreva a função leiaInt() que fizemos no desafio 104, 
# incluindo agora a possibilidade da digitação de um número de 
# tipo inválido. Aproveite e crie também uma função leiaFloat() 
# com a mesma funcionalidade.

def leiaint(msg):

    while True:
        
        try:
            n = int(input(msg))
        except(ValueError, TypeError):
            print('\033[31mERRO! Digite um número inteiro válido.\033[m')
            continue
        except KeyboardInterrupt:
            print('\033[31mEntrada de dados interrompida pelo usuario!\033[m')
            return 0
        else:
            return n



inteiro = leiaint('Digite seu número inteiro: ')

def leiafloat(msg):
    while True:
        try:
            n = float(input(msg))
        except ValueError:
            print('\033[31mERRO! Digite um número inteiro válido.\033[m')
        except KeyboardInterrupt:
            print('\033[31mEntrada de dados interrompida pelo usuario!\033[m')
            return 0
        else:
            return n

real = leiafloat('Digite seu número real: ')


print(f'o valor inteiro digitado foi {inteiro} e o real foi {real}')