# faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumenta.

salario = float(input('qual seu salário: '))
aumento = (1.15*salario)

print(f'uma funcionario que ganhava {salario}, com os 15% de aumento, subira para: {aumento}.')

salario = float(input('qual seu salário: '))
aumento = salario + (15/100*salario)

print(f'uma funcionario que ganhava {salario}, com os 15% de aumento, subira para {aumento}.')

#extra. para saber o preço acrecido de 10% na parcela e diminuido de 5% a vista

preco = float(input('escolha o preco: '))
vista = (95/100*preco)
parcelado = preco + (10/100*preco)

print(f'se você comprar a vista você paga apenas {vista}.\nmas se for parcelado você pagara {parcelado}')