# faça um programa que caucule todos os números ímpares que são múltiplos de três
# e que se encontram no intervalo de 1 até 500.

soma = 0 # essa variavel iria servir como acumulador. ela acumulara algo, nesse caso ele ira aculuclar todas as somas dos numeros impares multiplos de três.

cont = 0 # já esse será um contador ele irá servir para nós contarmos algo em especifico.

for c in range(3, 501, 3): # fiz um range que pula de 3 de três em três. que já começa no 3 e termina no 500.
    if c % 2 == 1: # aqui ele vai identificar se o número do range é impar.
        soma += c # aqui o acumulador irá acumulaor o total de toda a soma.
        cont += 1 # aqui ele irá informar quantos números se encaixaram nas instruções fornecidas

print(f'com a soma dos {cont} números solicitados a soma foi de: {soma}')