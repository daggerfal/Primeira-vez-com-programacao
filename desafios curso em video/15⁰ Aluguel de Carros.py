# Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado
# e a quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar, 
# sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.

dia = int(input('coloque a quantidade de dias que o carro foi alugado: '))
km = float(input('coloque a quantidade de km que o carro percorreu: '))
total = (dia*60) + (km*0.15)


print(f'você ficou por {dia} dias e percorreu {km}\no valor toral a ser pago será de: {total}')