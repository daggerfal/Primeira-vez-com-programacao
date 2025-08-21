# faça um algotmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.

preco = float(input('quanto custa seu produto? R$'))
desconto = (95/100*preco)

print(f'o produto que custava R${preco}, depois do desconto de 5%, começara a custar: R${desconto:.1f} .')

#extra desconto com porcentagem variavel e com numero variavel

nami = float(input('quanto custa seu produto? R$'))
zoro = float(input('de quanto será o desconto? % '))
desco = nami - (zoro/100*nami)

print(desco)