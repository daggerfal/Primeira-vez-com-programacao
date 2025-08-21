# desenvolva um programa que leia o primeiro termo e a razão de uma PA.
# no final, mostre os 10 primeiros termos dessa progressão.

print(f'''=======================================
       os 10 termos de uma PA
=======================================''')
termo = int(input('qual termo? '))
razao = int(input('razão: '))
decimo = termo + (10) * razao
for c in range(termo, decimo, razao):
    print(f'{c}', end='=>')
print('acabou!')