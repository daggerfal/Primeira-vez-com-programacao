# Crie um programa que leia vários números inteiros pelo teclado.
# No final da execução, mostre a média entre todos os valores
# e qual foi o maior e o menor valores lidos. O programa deve perguntar
# ao usuário se ele quer ou não continuar a digitar valores.

# caso queira tem como trocar o a maneira de parar o enquanto.
# podemos colocar while string in 'Ss' e teremos o mesmo resultado

maior = cont = soma_da_media = 0
string = ' '

while string != 'N':
    n = int(input('digite o número: '))
    cont += 1
    soma_da_media += n
    media = (soma_da_media/cont)

    if cont == 1: # aqui, caso a quantidade de números seja 1 ele ira considerar só esse número.
        maior = menor = n
    else:
        if n > maior: # substitui o maior número, caso exista um numero maior que o maior numero digitado antes.
            maior = n # substitui o menor número.
        if n < menor:
            menor = n

    string = str(input('quer continuar: [S/N] ')).strip().upper()[0] # sempre quando for uma string fazer o strip para tirar os espaços é o upper para deixar maiuscula para facil identificação do sistema

print(f'a media entre os numeros é de {media:.2f} e o total de numeros que se tem é {cont}')
print(f'o menor numero é {menor}, e o maior é {maior}')