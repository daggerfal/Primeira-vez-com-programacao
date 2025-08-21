# crie um programa que leia um frase qualquer digitada e diga se ela é
# um palindromo, desconsiderando os espaços.


letras = str(input('digite o que você quer: ')).strip().upper()
a = letras.split()
b = ''.join(a)

if b == b[::-1]:
    print(f'a palavra {letras} forma o nome: {letras[::-1]}, ou seja, forma um palindromo')
else:
    print(f'a palavra {letras} forma o nome: {letras[::-1]}, ou seja, não forma é palindromo')