# o mesmo professor de antes quer sortear a ordem de apresatação de trabalhos dos alunos.
# faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.

from random import shuffle

nome = (input('nome do primeiro aluno: '))
nome1 = (input('nome do segundo aluno: '))
nome2 = (input('nome do terceiro aluno: '))
nome3 = (input('nome do quarto aluno: '))
lista = [nome, nome1, nome2, nome3]

shuffle(lista) # shuffle faz uma lista organizada aleatoriamente 

print(lista)