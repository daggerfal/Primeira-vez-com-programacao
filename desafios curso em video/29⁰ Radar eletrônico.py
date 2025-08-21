# escreva um programa que leia a velocidade de um carro.
# se ele ultrapssar 80Km/h. mostre uma mensagem dizendo que ele foi multado
# a multa vai custar R$7.0 por cada km acima do limite.

velo = float(input('qual era a velicidade do carro: '))
if velo > 80:
    print(f'você estava a {velo}km/h em uma estrada de 80Km/h. você ultapassou o limite por {velo-80}Km/h e sua multa será de: R${(velo-80)*7}')