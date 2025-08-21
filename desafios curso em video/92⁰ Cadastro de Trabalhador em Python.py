# Crie um programa que leia nome, ano de nascimento e carteira de trabalho
# e cadastre-o (com idade) em um dicionário. Se por acaso a CTPS for
# diferente de ZERO, o dicionário receberá também o ano de contratação
# e o salário. Calcule e acrescente, além da idade, com quantos anos
# a pessoa vai se aposentar.

dicionario = {}
dicionario['Nome'] = str(input('Nome: ')).title().strip()
dicionario['ano'] = int(input('Ano de Nascimento: '))
dicionario['CTPS'] = int(input('Carteira de Trabalho [0 Se não tiver]: '))
if dicionario['CTPS'] != 0:
    dicionario['Salario'] = float(input('Digite seu salário: R$'))
    dicionario['Ano de Contratação'] = int(input('Qual o ano que você foi contratado? '))
    
from datetime import datetime
ano_atual = datetime.today().year
dicionario['idade'] = ano_atual - dicionario['ano']
aposentado = ano_atual - dicionario['Ano de Contratação']

print('=' * 80)

print(dicionario)
print(f'Seu nome é {dicionario['Nome']}')
print(f'idade é {dicionario['idade']}')
print(f'Nasceu em {dicionario['ano']}')
print(f'você foi contradado em {dicionario['Ano de Contratação']}')
print(f'seu salario é R${dicionario['Salario']}')

if aposentado >= 35:
    print(f'Você pode se aposentar, afinal já contribuiu {aposentado}')
else:
    print(f'Você só podera se aposentar com: {dicionario['idade'] + ((35 + dicionario["Ano de Contratação"]) - ano_atual)}')