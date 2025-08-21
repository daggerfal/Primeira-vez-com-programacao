# crie um programa que leia o ano de nascimento de sete pesssoas.
# no final, mostre quantas pessoas ainda não atigiram a maioridade e quantos já são maiores.

from datetime import date
a = date.today().year

totmaior = 0
totmenor = 0

for c in range(1, 8):
    ano = int(input(f'digite a data de nascimento da {c}⁰ pessoa: '))
    idade = (a - ano)
    if idade > 18:
        totmaior += 1
    else:
        totmenor += 1

print(f'existem {totmaior} pessoas maior de idade')
print(f'existem {totmenor} pessoas maior de idade')