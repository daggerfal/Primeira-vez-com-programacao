# escreva um programa que pergunta o salário de um funcionário e calcula o valor do seu aumento.
# para salários superiores a R$1250, calcule um aumento de 10%
# para os inferiores ou iguais, o aumento é de 15%.

salario = float(input('digite seu salário atual: R$'))

novo_15 = salario + (salario*15/100)
novo_10 = salario + (salario*10/100)

if salario > 1250.0:
    print(f'seu salário antigo era R${salario}. e novo salário será de: R${novo_10:.2f}.')
else:
    print(f'seu salário antigo era R${salario}. e novo salário será de: R${novo_15:.2f}.')