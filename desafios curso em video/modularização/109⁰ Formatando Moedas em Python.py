# Modifique as funções que form criadas no desafio 107 para que 
# elas aceitem um parâmetro a mais, informando se o valor 
# retornado por elas vai ser ou não formatado pela função 
# moeda(), desenvolvida no desafio 108.

from ex109 import moeda

p = float(input('Digite o número: '))
print(f'O dobro de {moeda.moeda(p)} é {moeda.dobro(p, True)}')
print(f'A metade de {moeda.moeda(p)} é {moeda.metade(p, True)}')
print(f'Se aumentamos 10% de {moeda.moeda(p)}, obtemos {moeda.aumento(p, 10, True)}')
print(f'Se diminuimos 13% de {moeda.moeda(p)}, obtemos {moeda.diminue(p, 13, True)}')