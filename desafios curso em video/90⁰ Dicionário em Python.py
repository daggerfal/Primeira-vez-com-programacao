# Faça um programa que leia nome e média de um aluno,
# guardando também a situação em um dicionário.
# No final, mostre o conteúdo da estrutura na tela.

dicioanario = {}

dicioanario['nome'] = str(input('Nome: ')).title().strip()
dicioanario['média'] = float(input(f'média de {dicioanario['nome']}: '))
if dicioanario['média'] >= 7:
    dicioanario['situação'] = 'Aprovado'
elif 5 <= dicioanario['média'] < 7:
    dicioanario['situação'] = 'Recuperação'
else:
    dicioanario['situação'] = 'Reprovado'
print(f'o nome é igual á {dicioanario['nome']}')
print(f'A média é igual a {dicioanario['média']}')
print(f'{dicioanario["situação"]}')