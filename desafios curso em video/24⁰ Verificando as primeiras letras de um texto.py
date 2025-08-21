# crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome 'santo'.

# meu codigo

cidade = input('digite o nome da cidade: ') # esse codigo ficou inperfeito pos ele só lé 'santa' com letras minusculas e sem falhas.

lista = cidade.split()
a = 'santo' in lista[0]

print(a)

#ou

cidade = input('digite o nome de sua cidade: ').strip() # esse ficou mais otimizado e consegue reconhecer o nome 'santo' de varias maneiras diferentes.

print(f'{cidade[:5].upper() == 'SANTO'}')