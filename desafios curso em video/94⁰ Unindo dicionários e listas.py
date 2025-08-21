# Crie um programa que leia nome, sexo e idade de várias,
# guardando os dados de cada pessoa em um dicionário e todos
# os dicionários em uma lista. No final, mostre: 
# A) Quantas pessoas foram cadastradas 
# B) A média de idade 
# C) Uma lista com as mulheres 
# D) Uma lista de pessoas com idade acima da média.

# tot_idade = 0
# lista = list()
# dicionario = dict()
# 
# while True:
# 
#     dicionario.clear
#     dicionario['Nome'] = str(input('Nome: ')).strip().title()
#     
#     dicionario['Sexo'] = ' '
#     while dicionario['Sexo'] not in 'MF':
#         dicionario['Sexo'] = str(input('sexo [M/F]? ')).strip().upper()[0]
#         if dicionario['Sexo'] != 'M' and dicionario['Sexo'] != 'F':
#             print('ERRO! Só é permitido F ou M')
#     
#     
# 
#     dicionario['Idade'] = int(input('Idade: '))
#     tot_idade += dicionario['Idade']
# 
#     lista.append(dicionario.copy())
# 
#     media = tot_idade/len(lista)
# 
# 
#     resp = ' '
#     while resp not in 'SN':
#         resp = str(input('Quer continuar [S/N]? ')).upper()[0].strip()
#         if resp != 'S' and resp != 'N':
#             print('ERRO! Só é permitido S ou N')
#     if resp == 'N':
#         break
#     
# print('='*10, 'programa encerrado.', '='*10)
# del dicionario
# 
# print(f'existem {len(lista)}⁰ pessoas')
# print(f'a média do total de idades é {media:.2f}')
# 
# print('As mulheres são ', end='')
# for c, i in enumerate(lista):
#     if i['Sexo'] == 'F':
#         print(f'[{i['Nome']}] ', end='')
# 
# print()
# print('=' * 3, 'pesssoas com idade acima da media'.title(), '='*3)
# 
# for c, i in enumerate(lista):
#     if i['Idade'] > media:
#         print(f'Nome = {i['Nome']}; Sexo = {i['Sexo']} Idade =  {i['Idade']}')
# print('='*15, f'Encerrado', '='*15)

# ou

galera = list()
pessoas = dict()
soma = 0
while True:
    pessoas.clear()
    pessoas['nome'] = str(input('Nome: '))
    while True:
        pessoas['sexo'] = str(input('Sexo: [M/F] ')).upper()[0].strip()
        if pessoas['sexo'] in 'FM':
            break
        print('ERRO! Por favor, digite apenas M ou F.')
    pessoas['idade'] = int(input('Idade: '))
    soma += pessoas['idade']
    galera.append(pessoas.copy())
    while True:
        resp = str(input('Quer continuar? [S/N] ')).upper()[0].strip()
        if resp in 'SN':
            break
        print('ERRO! Resposda apenas S ou N.')
    if resp == 'N':
        break

media = soma / len(galera)

print(f'Ao todo temos {len(galera)} pessoas cadastradas')
print(f'A média de idade é de {media:5.2f} anos')
print(f'As mulheres cadastradas foram ',end='')
for p in galera:
    if p['sexo'] in 'F':
        print(f'{p['nome']}',end='')
print()
print('lista das pessoas que estao a cima da media'.title())
for p in galera:
    if p['idade'] >= media:
        print('     ')
        