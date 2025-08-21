# Faça um programa que tenha uma função chamada área(),
# que receba as dimensões de um terreno retangular (largura e comprimento)
# e mostre a área do terreno


def area(larg, comp):
    area = larg * comp
    print(f'A aréa do terreno {larg}m x {comp}m é de {area}m²')

print('     controle de terreno'.title())
print('='*30)
l = float(input('Largura (m): '))
c = float(input('Comprimento (m): '))
area(c, l)