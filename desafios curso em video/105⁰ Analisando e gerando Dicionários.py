# Faça um programa que tenha uma função notas() que pode receber várias notas de alunos e
# vai retornar um dicionário com as seguintes informações:

# – Quantidade de notas
# – A maior nota
# – A menor nota
# – A média da turma
# – A situação (opcional)

def nota(*notas, sit=0):
    '''
    função para ler e analizar as notas de varios alunos 
    param notas: uma ou mais ou mais de alunos
    param sit: (Opcional) serve para demostrar a situação das notas, deve ser indicado se essas situação vai aparecer ou não
    retorn: dicionário com varias informações sobre a situação da turma.
    '''

    soma = 0
    dicionario = dict()

    dicionario['total'] = len(notas)

    dicionario['maximo'] = max(notas)

    dicionario['mínimo'] = min(notas)
    
    for c in notas:
        soma += c
    dicionario['media'] = float(f'{soma/len(notas):.2f}')
    
    
    if sit == True:
        if dicionario['media'] < 5:
            dicionario['situação'] = 'Ruim'
        elif 5 <= dicionario['media'] <= 7:
            dicionario['situação'] = 'Legal'
        else:
            dicionario['situação'] = 'Muito boa'


    print(dicionario)
            

nota(10,21,44,8,14,12,0,21)