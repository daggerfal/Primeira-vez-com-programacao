# faça um programa que consiga exibir a media de notas de algo
# nesse caso irei utilizar um aluno quaçquer, cujo ele tirou 3 notas (quaisquer) séra dividido por 3

a = float(input('coloque sua nota: '))
b = float(input('coloque sua nota: '))
c = float(input('coloque sua nota: '))

media = ((a+b+c)/3)

print(f'se suas notas são {a} e {b} e {c}. sua media é {media:.1f}')
if media < 7:
    print('você precisa estudar')
else:
    print('parabéns')