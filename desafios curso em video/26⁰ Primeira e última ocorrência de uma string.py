# faça um programa que leia qualuqer frase pelo teclado e mostre:
# 
# - quantos vezes aparece a letra 'a'.
# - em que posição ela aparece a primeira vez.
# - em que posição ela aparece pela ultima vez.

nome = str(input('digite seu nome: ')).upper().strip()

print(f'existem {nome.count('A')} letras a em sua composição ')
print(f'ela aparece primeiro na posição: {nome.find('A')+1}')
print(f'ela aparece pela ultima vez em: {nome.rfind('A')+1}')