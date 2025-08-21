# crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela tem na carteira

real = float(input('coloque quantos reais você possui: R$'))
conversao_dolar = real/5.9
conversao_euro = real/6.3
conversao_canada = real/4.1

print(f'você pode converter R${real} em US${conversao_dolar:.2f}. Euro: €{conversao_euro:.2f}. franco canadense: C${conversao_canada:.2f}.')