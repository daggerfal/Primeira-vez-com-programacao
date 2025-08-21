# Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas.
# No final do programa, mostre: a média de idade do grupo,
# qual é o nome do homem mais velho e quantas mulheres têm menos de 20 anos.


macho = 0 # para acumular a quantidade de macho.
femea = 0 # para acumular a quantidade de femea.
idade_da_femea_com_menos_de_20 = 0 # para acumular a quantidade de femea com menos de 20 anos.
nome_do_mais_velho = '' # ta servindo para prender o nome da pessoa mais velha.
nome_do_macho_mais_velho = ''
idade_do_macho_mais_velho = 0
idade_do_mais_velho = 0 # para mantem idade da pessoa mais velha.
idade_para_media = 0 # para acumular a quantidade total da soma das idades para fazer a media entre elas.

for pessoas in range(1, 5):
    print(f'==========={pessoas}⁰ PESSOA==========')
    nome = str(input('nome: ')).strip() # vai deixar o nome 'preso' dentro da variavel nome. e se por acaso ele atender as condições abaixo.

    idade = int(input('idade: ')) # aqui o input vai ficar armazenda dentro da variavel idade.

    idade_para_media += idade # aqui vamos pegar os numeros inteiros da variavel idade vão ser somados.
    media = (idade_para_media/pessoas) # aqui o total da soma será dividido por quatro para nos dar a média.

    if idade > idade_do_mais_velho: # aqui ele vai comparar as idades imputadas e ira substituir dentro da variavel idade_do_mais_velho se a idade da pessoa for maior que a idade dentro da variavel idade_do_mais_velho.
        idade_do_mais_velho = idade # a idade do mais velho vai ficar preso dentro dessa variavel e vai sendo substitudo se a condição de cima for atendida.
        nome_do_mais_velho = nome # o nome da pessoa mais velha vai ficar 'preso' aqui se os requisitos das condições de cima forem cumprindo.


    femea_ou_macho = str(input('sexo F/M: ')).upper().strip()  # vai deixar a a string digitada sem espaços antes e depois. alem de deixar em maiuscula para deixar a identificação mais facil.

    if femea_ou_macho == 'F': # caso o usuario digite f. ele ficara armazenado no femea assim informando a quantidade de femeas.
         femea += 1
         if idade < 20:
           idade_da_femea_com_menos_de_20 += 1 # caso as duas condições de cima forem atendidas adiciona um dentro da variavel idade_da_femea_com_menos_de_20.
    elif femea_ou_macho == 'M': # a mesma coisa que o de femea só que pra macho.
         macho += 1
         if idade > idade_do_macho_mais_velho:
            idade_do_macho_mais_velho = idade
            nome_do_macho_mais_velho = nome

    
print(f'A média na idade dos quatro é de {media}')
print(f'O candidato(a) mais velha é {nome_do_mais_velho.upper()} e o ela(e) tem {idade_do_mais_velho}')
print(f'a nome do homem mais velho e {nome_do_macho_mais_velho.upper().strip()}')
print(f'Dentro do grupo, existem {femea} mulheres e {macho} homens')
print(f'Dentre os candidatos {femea} são mulheres, e {idade_da_femea_com_menos_de_20} tem menos de 20')