# Refaça o DESAFIO 51, lendo o primeiro termo e a razão de uma PA, 
# mostrando os 10 primeiros termos da progressão usando a estrutura while.

primeiro = int(input('digite seu primeiro termo: '))
razao = int(input('digite a razão: '))
termo = primeiro
cont = 1
total = 0
mais = 10
while mais != 0:
    total += mais
    while cont <= total:
        print(f'{termo} > ',end='')
        termo += razao
        cont += 1
    print('pausa')
    mais = int(input('quantos termos você quer mostrar a mais '))
print('fim')