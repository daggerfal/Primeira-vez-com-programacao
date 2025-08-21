# faça um programa que leia o nome completo de uma pessoa,
# mostrando em seguida o primeiro e o último nome separado.

nome = input('diga seu nome: ').split()

print(f'seu primeiro nome é: {nome[0]}')
print(f'seu ultimo nome é: {nome[-1]}') # esse -1 faz o computador pegar a letra de um nome. MAS
                                        # nesse caso nos estamos utilizando para pegar a ultima
                                        # linhas de uma lista de palavras que foi trasformada pelo split()

#ou

nome = input('diga seu nome: ').split()

print(f'seu primeiro nome é: {nome[0]}')
print(f'seu ultimo nome é: {nome[len(nome)-1]}')
