# Crie um módulo chamado moeda.py que tenha as funções incorporadas 
# aumentar(), diminuir(), dobro() e metade(). 
# Faça também um programa que importe esse módulo 
# e use algumas dessas funções.

from ex107 import moeda

p = float(input('Digite o número: '))
print(f'O dobro de {p} é {moeda.dobro(p)}')
print(f'A metade de {p} é {moeda.metade(p):.2f}')
print(f'Se aumentamos 10% de {p}, obtemos {moeda.aumento(p, 10):.2f}')
print(f'Se diminuimos 13% de {p}, obtemos {moeda.diminue(p, 13):.2f}')