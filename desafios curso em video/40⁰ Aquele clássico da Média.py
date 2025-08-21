# crie um programa que leia duas notas de um aluno e calcule sua média, mostrando
# uma mensagem no final, de acordo com a média atingida:
# - média abaixo de 5.0: reprovado
# - média entre 5.0 e 6.9: recuperação
# - média 7.0 ou superior: aprovado

nota1 = float(input('digite sua primeira nota: '))
nota2 = float(input('digite sua segunda nota: '))
media = (nota1 + nota2) / 2

print(f'suas notas foram: {nota1:.1f} e {nota2:.1f}. é sua mŕdia foi: {media:.1f}')
if media < 5.0:
    print('você foi REPROVADO!')
elif media >= 5.0 and media < 7:
    print('você ficou RECUPERAÇÃO!')
else:
    print('você foi APROVADO!')