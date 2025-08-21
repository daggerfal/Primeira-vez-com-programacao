# um professor quer sortear um dos seus quatro alunos para apagar o quadro. 
# faça um programa que ajude ele, lendo o nome deles e escrevendo o nome do escolhido.

from random import choice

nome = (input('nome do primeiro aluno: '))
nome1 = (input('nome do segundo aluno: '))
nome2 = (input('nome do terceiro aluno: '))
nome3 = (input('nome do quarto aluno: '))

lista = [nome, nome1, nome2, nome3] # para o random funcionar primeiro você deve colocar o nome dos alunos em uma lista.
                                    # e para criar essa lista deve-se usar os [conchetes]
sorteado = choice(lista) # agora utilizar o choice ou o ramdom.choice para fazer uma escolha aleatoia para essa lista criada.

print(sorteado)
