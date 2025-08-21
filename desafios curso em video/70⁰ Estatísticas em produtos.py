# crie um programa que leia o nome e o preço de vários produtos. O programe deverá perguntar
# se o usuário vai continuar. no final, mostre:
# a) qual é o total gasto na compra.
# b) quantos produtos custam mais de R$1000.
# c) qual é o nome do produto mais baroto.

soma = mais_de_1000 = 0
nome_do_mais_barato = ''
preco_produto_mais_barato = float('inf') # isso faz o número float tender ao infinito


print('''=========== GRANDE LOJÃO ===========''')
while True:
    nome = str(input('\nNome do Produto: '))
    preco = float(input('digite o Preço: '))
    soma += preco

    if preco < preco_produto_mais_barato : # se por um acaso o preço for menor que o número que tende ao infinito o if será atendido
        preco_produto_mais_barato = preco # e o preço desse produto fica preso aqui
        nome_do_mais_barato = nome # e o nome aqui 

    if preco > 1000:
        mais_de_1000 += 1

    s_n = ' '
    while s_n not in 'SN':
        s_n = str(input('Quer Continuar? [S/N] ')).strip().upper()[0]
    if s_n == 'N':
        break

print('{} fim do programa').format('='^40)
print(f'O tatal da compra será de R${soma:.2f}')
print(f'A {mais_de_1000} que custam mais de R$1000')
print(f'O nome do produto mais barato é {nome_do_mais_barato.upper()} que custa R${preco_produto_mais_barato:.2f}')