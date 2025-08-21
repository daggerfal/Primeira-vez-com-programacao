# desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu imc
# e mostre seu status, de acordo com a tabela abaixo:

# - abaixo de 18.5: abaixo do peso
# - entre 18.5 e 25: peso ideal
# - 25 até 30: sobrepeso
# - 30 até 40: obesidade
# - acima de 40: obesidade mórbida

altura = float(input('digite sua altura: '))
peso = float(input('digite seu peso: '))

imc = peso / altura ** 2

print(f'seu imc é {imc:.2f}')
if imc < 18.5:
    print('abaixo do peso')
elif imc <= 25:
    print('Parabens! você está com o peso ideal')
elif imc <= 30:
    print('sobrepeso')
elif imc <= 40:
    print('obesidade')
else:
    print('obesidade mórbida')