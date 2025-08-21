# Crie um programa que tenha uma dupla totalmente preenchida com
# uma contagem por extenso, de zero até vinte. Seu programa deverá
# ler um número pelo teclado (entre 0 e 20) e mostrá-lo por extenso.

zero_vinte = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 
              'dez', 'onze', 'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 
              'dezessete' 'dezoito', 'dezenove', 'vinte')

while True:
    n = int(input('digite um numero de 0 a 20: '))
    if 0 <= n <= 20:
        break
    print('tente novamente')
print(f'você digitou o número {zero_vinte[n]}')