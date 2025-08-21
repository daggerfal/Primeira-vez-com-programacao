# faça um programa que leia o sexo de uma pessoa, mas só aceite os valores 'M' ou'F'.
# caso esteja errado, peça a digitação novamente até ter umvalor correto.

macho_femea = str(input('digite seu sexo: [M/F] ')).strip().upper()[0] # esse upper()[0] serve para contar só a primeira letra em maiusculo
while macho_femea not in 'FfMm': # avalia se há um letra f ou m dentro da string digitada
    print('dados invalidos!') # caso sejá digitado qualquer coisa que não seja as letras M ou F
    macho_femea = str(input('digite se sexo: [M/F] ' )).strip().upper()[0] # faz a mesma coisa só que ate o usuario acertar
print(f'você se registrou como {macho_femea}')