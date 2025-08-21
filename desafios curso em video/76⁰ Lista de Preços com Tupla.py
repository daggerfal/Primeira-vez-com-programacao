# Crie um programa que tenha uma tupla única com nomes de produtos
# e seus respectivos preços, na sequência. No final, mostre
# uma listagem de preços, organizando os dados em forma tabular.

lista = ('lapis', 1.20,
         'caneta', 3.50,
         'caderno', 8.0,
         'mochila', 50.0,
         'lapiszeira', 4.0,
         'borracha', 2.0,
         'estojo', 7.50,
         'livro', 8.0)
print('='*40)
print(f'{'LISTA DE PREÇOS':^40}')
print('='*40)
for pos in range(0, len(lista)):
    if pos % 2 == 0:
        print(f'{lista[pos]:.<30}', end='')
    else:
        print(f'R${lista[pos]:>6.2f}')
print('='*40)