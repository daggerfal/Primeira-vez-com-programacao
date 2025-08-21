# Crie um programa que gerencie o aproveitamento de um jogador
# de futebol. O programa vai ler o nome do jogador e quantas
# partidas ele jogou. Depois vai ler a quantidade de gols feitos
# em cada partida. No final, tudo isso será guardado em um
# dicionário, incluindo o total de gols feitos durante o campeonato.

gols = list()
dicionario = dict()

dicionario['Nome'] = str(input('Nome do jogador: ')).title().strip()

quantidade_partidas = int(input(f'Quantas partidas {dicionario["Nome"]} jogou? '))

for c in range(1, quantidade_partidas+1):
    gols.append(int(input(f'Quantos gols ele fez na {c}⁰ partida? ')))
dicionario['Gols'] = gols[:]
dicionario['Total'] = sum(gols)

print('=' * 50)
print(dicionario)
print('=' * 50)
print(f'O nome do jogador é {dicionario['Nome']}')
print(f'Ele fez {dicionario['Gols']} Gols')
print(f'E o total de gols realizados é {dicionario['Total']}')
print('=' * 50)
print(f'O jogador {dicionario['Nome']} jogou {quantidade_partidas}⁰ partidas')
for c in range(quantidade_partidas):
    print(f'Na {c+1}⁰ partida, ele fez {dicionario["Gols"][c]} Gols')
print(f'E no total ele fez {dicionario['Total']} gols')