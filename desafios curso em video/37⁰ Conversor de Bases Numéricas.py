# escreva um programa que leia um número inteiro qualquer e
# peçapara o usuario escolher qual será a base de conversão.

# 1 para binário
# 2 para octal
# 3 para hexadeciaml

num1 = int(input('coloque o número que você deseja transformar: '))
print('''escolha uma das bases para a conversão
[1] converter para BINARIO
[2] converter para OCTAL
[3] converter para HEXADECIMAL''')

escolha = int(input('sua opção: '))
if escolha == 1:
    print(bin(num1)[2:])
elif escolha == 2:
    print(oct(num1)[2:])
elif escolha == 3:
    print(hex(num1)[2:])
else:
    exit()
