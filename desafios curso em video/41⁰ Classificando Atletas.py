# confederação nacional de natação precisa de um programa que leia
# o ano de nascimento de um atleta e mostre sua categoria, de
# acordo com a sua idade:

# - até 9 anos: mirim
# - até 14 anos: infatil
# - até 19 anos: junior
# - até 20 anos: sênior
# - acima: master

from datetime import date

ano = int(input('digite o ano que você nasceu: '))
idade = date.today().year-ano

if idade <= 9:
    print(f'o atleta tem {idade} mirim')
elif idade <= 14:
    print(f'o atleta tem {idade} infatil')
elif idade <= 19:
    print(f'o atleta tem {idade} junior')
elif idade <= 20:
    print(f'o atleta tem {idade} sênio')
else:
    print(f'o atleta tem {idade} master')