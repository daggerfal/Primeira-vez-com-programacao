# escreva um programa para aprovar o empréstimo bancário para a compra de uma casa.
# O programa vai perguntar o valor da casa, o salário do comprador e em
# quantos anos ele vai pagar.

# calcule o valor da prestação mensal, sabendo que ela não pode excedeer 30% do
# salário ou então o empréstimo será negado.

salario = float(input('quanto você ganha? R$'))
casa = float(input('quanto custa sua casa? R$'))
ano = int(input('em quantos ano você pretende pagar? '))

prestacao = casa/(ano*12)
exceder = (salario*30/100)

print(f'para pagar uma casa de R${casa:.2f} com um salário de R${salario:.2f} em {ano} anos. a prestação será de: {prestacao:.2f}')

if exceder >= prestacao:
    print('EMPRESTIMO APROVADO')
else:
    print('EMPRESTIMO NEGADO')