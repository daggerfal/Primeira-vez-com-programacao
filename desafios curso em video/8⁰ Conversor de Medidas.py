# escreva um programa que leia um valor em metros e o exiba convertido em centimetros e millimetros
# extra faça esse programa ir além

m = float(input('escreva o metro que você quer trasformar em outras medidas: '))

quilometro = m/1000
hecto = m/100
deca = m/10
dec = m*10
cent = m*100
milime = m*1000

print(f'quilometro: {quilometro}km\nhectometro: {hecto}hm\ndecametro: {deca}dam\nmetros: {m}m\ndecametro: {dec}dm\ncentimetros: {cent}cm.\nmilimetros: {milime}mm')
