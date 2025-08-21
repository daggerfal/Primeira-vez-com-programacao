# Faça um programa que mostre a tabuada de vários números, 
# um de cada vez, para cada valor digitado pelo usuário.
# O programa será interrompido quando o número solicitado for negativo.

while True:
    n = int(input('digite o número que você quer ver a tabuada: '))
    if n < 0:
        break
    print('-'*20)
    for tabuada in range(1, 11):
        print(f'   {n} x {tabuada} = {tabuada*n}')
    print('-'*20)
print('programa encerrado')