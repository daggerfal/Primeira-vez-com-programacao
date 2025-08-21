# maior e menor de uma sequencia.

menor = maior = 0

for pessoas in range(1, 6):
    peso = float(input(f'qual o o peso da {pessoas}⁰ pessoa'))
    if pessoas == 1:
        maior = menor = pessoas
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso

print(f'o seu maior peso lido foi de {maior}KG')
print(f'o seu menor peso lido foi de {menor}KG')