# Dentro do pacote utilidadesCeV que criamos no desafio 111,
# temos um módulo chamado dado. Crie uma função chamada leiaDinheiro()
# que seja capaz de funcionar como a função imput(), mas com uma
# validação de dados para aceitar apenas valores que seja monetários.

from ex112 import dado
from ex112 import moeda

p = dado.leiadinheiro('Digite o preço: R$')
moeda.resumo(p, 85, 20)