

def linha(tam = 42):
    return '-' * tam

def cabeçalho():
    print(linha())
    print('MENU PRINCIPAL'.center(42))
    print(linha())

def menu(lista):

    cabeçalho()
    c = 1
    for i in lista:
        print(f'{c} - {i}')

        c += 1
    linha()
    
    opc = leia_int()
    
