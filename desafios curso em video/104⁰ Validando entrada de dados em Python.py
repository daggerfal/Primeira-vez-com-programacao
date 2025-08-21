# Crie um programa que tenha a função leiaInt(), que vai funcionar de forma
# semelhante ‘a função input() do Python, só que fazendo a validação para
# aceitar apenas um valor numérico. Ex: n = leiaInt(‘Digite um n: ‘)

def leiaInt(mensagem):
    while True:
        num_str = input(mensagem)
        try:
            num_int = int(num_str)
            return num_int
        except ValueError:
            print('\033[31mERRO! Digite um número inteiro válido.\033[m')

# Programa principal
n = leiaInt('Digite um número: ')
print(f'Você digitou o número {n}')