# Crie um programa onde o usuário digite uma expressão
# qualquer que use parênteses. Seu aplicativo deverá analisar
# se a expressão passada está com os parênteses abertos
# e fechados na ordem correta.

esxp = str(input('digite a expressão: '))

pilha = []

for simb in esxp:
    if simb == '(':
        pilha.append('(')
    elif simb == ')':
        if len(pilha) > 0:
            pilha.pop()
        else:
            pilha.append(')')
            break

if len(pilha) == 0:
    print('sua expressão está válida!')
else:
    print('sua expressão está invalida!')