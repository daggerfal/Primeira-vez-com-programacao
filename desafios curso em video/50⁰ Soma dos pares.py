# desenvolva um programa que leia seis números e mostre a soma
# apenas daqueles que forem pares. se o valor digitado for impar,
# desconsidere-o

soma = 0
cont = 0
for c in range(1, 7):
    numeros = int(input(f'digite seu {c}⁰ valor: '))
    if numeros % 2 == 0:
        cont += 1
        soma += numeros
print(f'{cont} números eram validos e a soma entre eles foi de: {soma}')