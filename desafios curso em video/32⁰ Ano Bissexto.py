# faça um programa que leia um ano qualquer e mostre se ele é bissexto.

from datetime import date

ano = int(input('se colocar 0 analisa o ano atual. qual o ano que você deseja analizar? '))
if ano == 0:
    print(date.today().year) # essa date todey year serve para informar o ano atual que está presente no computador.

if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0): # ano bissexto é divisivel por 4, mas a exceção é aqueles multiplos de 100 e que não e um multiplo de 400.
    print('seu ano é bissexto')
else:
    print('seu ano não é bissexto')