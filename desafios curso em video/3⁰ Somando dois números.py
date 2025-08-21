# crie também uma forma de fazer o usuario digitar o nome, a idade e o peso. e o sistema responder com os os respectivos valores.

nome = input('qual seu nome? ')
idade = input('qual sua idade? ')
peso = input('qual se peso? ')

print('seu nome é:', nome, 'sua idade é:', idade,'e seu peso é:', peso)

# Crie um metodo para fazer um usuario somar dois numeros digitados qualquer

num1 = int(input('coloque seu 1⁰ numero: ')) # o input serve para fazer o usuario digitar algo 
num2 = int(input('Coloque seu 2⁰ numero: ')) # o int, foi pra 'trasformar' o input do usuario em int

print('sua soma foi', num1+num2)

#ou

n1 = int(input('coloque seu numero: '))
n2 = int(input('coloque seu numero: '))
soma = n1 + n2
print('o numero', n1, 'mais o', n2, 'resulta em' , n1+n2)

#ou

n1 = int(input('coloque seu numero: '))
n2 = int(input('coloque seu numero: '))
r = n1 + n2
print('seu numero {} mais o {} é igual a {}.'.format(n1, n2, r))

#ou

s1 = int(input('coloque seu numero: '))
s2 = int(input('coloque seu numero: '))
t = s1 + s2
print(f'a soma entre os numeros {s1} e {s2} será {t}')

