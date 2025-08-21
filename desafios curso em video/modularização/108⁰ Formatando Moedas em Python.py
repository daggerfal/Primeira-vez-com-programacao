# Adapte o código do desafio #107, criando uma função 
# adicional chamada moeda() que consiga mostrar os 
# números como um valor monetário formatado.

from ex108 import moeda


p = float(input('Digite o número: '))
print(f'O dobro de {moeda.moeda(p)} é {moeda.moeda(moeda.dobro(p))}')
print(f'A metade de {moeda.moeda(p)} é {moeda.moeda(moeda.metade(p))}')
print(f'Se aumentamos 10% de {moeda.moeda(p)}, obtemos {moeda.moeda(moeda.aumento(p, 10))}')
print(f'Se diminuimos 13% de {moeda.moeda(p)}, obtemos {moeda.moeda(moeda.diminue(p, 13))}')