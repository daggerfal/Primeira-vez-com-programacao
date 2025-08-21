# Crie um programa que tenha uma função chamada voto() que vai receber como parâmetro
# o ano de nascimento de uma pessoa, retornando um valor literal indicando se uma pessoa
# tem voto NEGADO, OPCIONAL e OBRIGATÓRIO nas eleições.

from datetime import datetime

def voto(ano):
    a = datetime.today().year
    idade = a - ano
    if idade < 15:
        print('Não é preciso votar.')
    elif 16 <= idade <= 18:
        print('voto opcinal')
    else:
        print('voto obrigatorio')


voto(int(input('Digite seu ano de nascimento: ')))