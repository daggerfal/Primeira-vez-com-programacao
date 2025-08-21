# faça um programa que leia 3 numeros e mostre qual o maior e o menor entre eles.

n1 = float(input('digite seu primeiro número: '))
n2 = float(input('digite seu segundo número: '))
n3 = float(input('digite seu terceiro número: '))

menor = n1 # vai analizar o menor número
if n2<n1 and n2<n3:
    menor = n2
if n3<n1 and n3<n2:
    menor = n3

maior = n1 # vai analizar o menor número
if n2>n1 and n2>n3:
    maior = n2
if n3>n1 and n3>n2:
    maior = n3

print(f'maior número é: {maior}')
print(f'menor número é: {menor}')