# Aprimore o desafio 93 para que ele funcione com 
# vários jogadores incluindo um sistema de
# visualização de detalhes do aproveitamento
# de cada jogador.

# Crie um programa que gerencie o aproveitamento de um jogador
# de futebol. O programa vai ler o nome do jogador e quantas
# partidas ele jogou. Depois vai ler a quantidade de gols feitos
# em cada partida. No final, tudo isso será guardado em um
# dicionário, incluindo o total de gols feitos durante o campeonato.

jogadores = list()
tot = 0
gols = list()
dicionario = dict()

while True:

    gols.clear()
    dicionario.clear()

    dicionario['Nome'] = str(input('Nome do jogador: ')).title().strip()

    quantidade_partidas = int(input('Quantas partidas? '))

    for c in range(1, quantidade_partidas+1):
        gols.append(int(input(f'Quantos gols ele fez na {c}⁰ partida? ')))
    dicionario['Gols'] = gols[:]

    for c in gols:
        tot += c
    dicionario['Total'] = tot

    jogadores.append(dicionario.copy())
    tot = tot - tot
    
    conti = ' '
    while conti not in 'SN':
        conti = str(input('Quer continuar [S/N]?')).upper()[0].strip()
    if conti == 'N':
        break

print('='*40)
print(f'{'Cod.':<6}{'Nome':<7}{'Gols':>8}{'Total':>14}')
print('='*40)
for c, i in enumerate(jogadores):
    print(f'{c:>2} {i['Nome']:>7}      {i['Gols']}     {i['Total']}')

while True:
    busca = int(input('Mostrar dados de qual jogador? '))
    if busca == 999:
        print('========== Finalizado ==========')
        break
    if busca > len(jogadores):
        print(f'ERRO! Não existe jogador com codigo {busca}.')
    else:
        print(f'Levantamento do jogador {jogadores[busca]['Nome']}')
        for i, g in enumerate(jogadores[busca]['Gols']):
            print(f'No jogo {i+1} ele fez {g} Gols.')
        print('='*40)