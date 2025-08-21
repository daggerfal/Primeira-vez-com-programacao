# Faça um programa que tenha uma função chamada ficha(), que receba dois
# parâmetros opcionais: o nome de um jogador e quantos gols ele marcou.
# O programa deverá ser capaz de mostrar a ficha do jogador, mesmo que
# algum dado não tenha sido informado corretamente.

def ficha(no, go):
    if no == '':
        no = '<desconhecido>'
    if go == '':
        go = 0

    print(f'O jogador {no} fez {go} gol(s) no campeonato')

ficha(input('Nome: '), input('Gols: '))