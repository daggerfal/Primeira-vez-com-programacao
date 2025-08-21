# desenvolva um programa que pergunte a distância em Km. cacule
# o preço da passagem, cobrando R$0.50 por Km para viagens de até 200Km
# e R$0.45 para viagens mais longas.

distancia = int(input('coloque a sua distancia: '))
if distancia <= 200:
    print(f'sua viagem é de {distancia}Km e sua passagem vai custar R${distancia*0.5}')
else:
    print(f'sua viagem é de {distancia}Km e sua passagem vai custar R${distancia*0.45}')