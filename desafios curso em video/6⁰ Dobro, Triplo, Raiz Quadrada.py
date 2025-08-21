# criar um algoritmo que leia um numero e mostre o seu dobro, triplo e raiz quadrada

n1 = int(input('coloque seu numero: '))
m = n1*2
m3 = n1*3
r = n1**(1/2)

print('seu numero é: {}.\no dobro é: {}.\no triplo é: {}.\ne a raiz de {} quadrada é: {:.2f}'.format(n1, m, m3, n1, r))

#ou 

n1 = int(input('coloque seu numero: '))
m = n1*2
m3 = n1*3
r = n1**(1/2)

print(f'seu numero é: {n1}.\no dobro é: {m}.\no triplo é: {m3}.\ne a raiz de {n1} é: {r:.2f}')