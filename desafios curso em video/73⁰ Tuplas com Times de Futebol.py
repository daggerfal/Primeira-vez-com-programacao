# Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do 
# Campeonato Brasileiro de Futebol, na ordem de colocação. Depois mostre:
# 
# a) Os 5 primeiros times.
# b) Os últimos 4 colocados.
# c) Times em ordem alfabética.
# d) Em que posição está o time da Chapecoense.

times = 'Botafogo', 'Palmeiras', 'Fortaleza', 'Internacional', 'Flamengo', 'São Paulo', 'Cruzeiro', 'Bahia', 'Corinthians', 'Vitória', 'Vasco', 'Juventude', 'Grêmio', 'Fluminense', 'Atlético-MG', 'RB Bragantino', 'Sport' , 'Nautico', 'Santa', 'Ceará'

print('='*100)
print(f'lista de times do brasilerão: {times}')
print('='*100)
print(f'os cinco primeiros são os {times[:5]}')
print('='*100)
print(f'os quatro ultimos são {times[-4:]}')
print('='*100)
print(f'nomes em ordem alfabetica: {sorted(times)}')
print('='*100)
print(f'o time do flamengo está em: {times.index('Flamengo')+1}⁰ posição')