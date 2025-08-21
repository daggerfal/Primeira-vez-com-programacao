# faça um programa que leia de 0 a 9999 e mostre na tela cada um dos digitos separados.
# exemplo: digite um numero: 1834
#
# unidade: 4
# dezena: 3
# centena: 8
# milhar: 1

numero_digitado = str(input('digite seu numero: ')) # não consegue reconhecer se eu digitar só a unidade ou dezena.

separação = ' '.join(numero_digitado)
lista = separação.split()

print(f'seu numero foi de: {numero_digitado}')
print(f'a unidade foi de: {lista[3]}')
print(f'a dezena foi de: {lista[2]}')
print(f'a centena foi de: {lista[1]}')
print(f'o milhar foi de: {lista[0]}')

#ou

numero_digitado = str(input('digite seu numero: '))

print(f'seu numero foi de: {numero_digitado}')
print(f'a unidade foi de: {numero_digitado[3]}')
print(f'a dezena foi de: {numero_digitado[2]}')
print(f'a centena foi de: {numero_digitado[1]}')
print(f'o milhar foi de: {numero_digitado[0]}')

#ou

numero_digitado = int(input('digite seu numero: ')) # esse codigo consegue reconhcer quando alguém digita apenas um número difrentes dos outros dois.
u = numero_digitado//1%10
d = numero_digitado//10%10
c = numero_digitado//100%10
m = numero_digitado//1000%10

print(f'seu numero foi de: {numero_digitado}') 
print(f'a unidade foi de: {u}')
print(f'a dezena foi de: {d}')
print(f'a centena foi de: {c}')
print(f'o milhar foi de: {m}')
