# Crie um programa que leia a idade e o sexo de várias pessoas.
# A cada pessoa cadastrada, o programa deverá perguntar
# se o usuário quer ou não continuar. No final, mostre:
# A) quantas pessoas tem mais de 18 anos.
# B) quantos homens foram cadastrados. 
# C) quantas mulheres tem menos de 20 anos. 

maior_de_idade = mulher_menos_20 = quantidade_homem = 0

while True:
    print('''=====================================
        cadastre uma pessoa
=====================================''')
    idade = int(input('idade: '))

    if idade > 18:
        maior_de_idade += 1

    macho_femea = ' '
    while macho_femea not in 'MF':
        macho_femea = str(input('sexo: [M/F] ')).upper()[0].strip()

        if macho_femea == 'M':
            quantidade_homem += 1

        if macho_femea == 'F' and idade < 20:
            mulher_menos_20 += 1

    continuacao = ' '
    while continuacao not in 'SN':
        continuacao = str(input('quer continuar? [S/N] ')).upper()[0].strip()
    if continuacao == 'N': 
       break
    

print('============ FIM DO PROGRAMA ==========')
print(f'{maior_de_idade} pessoas são maior de idade.\n{quantidade_homem} são homens\n{mulher_menos_20} mulheres tem menos de 20 anos.')