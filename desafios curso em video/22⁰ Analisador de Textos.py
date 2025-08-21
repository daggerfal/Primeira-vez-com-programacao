# crie um programa que leia o nome completo de uma pessoa e mostre:
#- o nome com todas as letras maiúsculas.                 
#- o nome com todas as letras minúsculas.                 
#- quantos letras ao todo (sem considerar os espaços).    
#- quantas letras tem o primeiro nome.                    

nome_da_pessoa = str(input('coloque seu nome: ')).strip()


mauscu = nome_da_pessoa.upper() #coloca o nome em maiúsculo
minuscu = nome_da_pessoa.lower() # coloca o nome em minúsculo

lista = nome_da_pessoa.split() # separa o nome em uma lista
total_de_letras_sem_espaço = ''.join(lista) # junta tudo sem espaço também podemos utilizar o len(nome_da_pessoa) - nome_da_pessoa.count(' ')

primeiro_nome = lista # retorna só o primeiro nome da lsita

print(f'seu nome em maiusculo é: {mauscu}')
print(f'seu nome em minusculo é: {minuscu}')
print(f'ao todo ele possui {len(total_de_letras_sem_espaço)} letras') # lê o total de letras sem espaço
print(f'seu primeiro nome é {primeiro_nome[0]} e ao todo ele possui {len(primeiro_nome[0])} letras') # lê o total de caracteres da primeira lista

#ou

nome = str(input('digite seu nome: ')).strip()

print(nome.upper())
print(nome.lower())
print(len(nome) - nome.count(' '))
print(nome.find(' '))