# faça um programa que leia a largura e a altura de uma parede em metros,
# calcule a sua área e a quantidade de tinta necessaria para pintá-la,
# sabendo que cada litro de tinta, pinta uma área de 2m².

largura = float(input('qual a largura: '))
altura = float(input('qual a altura: '))

area = altura*largura
tinta = area/2

print(f'a suas dimenções são: {largura} x {altura}. e a areá será: {area}m².\ne a tinta necessaria será de: {tinta:.2f}l.')

#extra. fazer o mesmo que o de cima so que agora com 3 variaveis e gastando 1l de tinta a cada 3 metros.


largura = float(input('qual a largura: '))
altura = float(input('qual a altura: '))
comprimento = float(input('qual o comprimento: '))

perimetro = (altura*largura*2)+(altura*comprimento*2)+(largura*comprimento*2)
tinta = perimetro/3

print(f'o perimetro será de: {perimetro}m².\ne a tinta necessaria será de: {tinta:.2f}l.')
