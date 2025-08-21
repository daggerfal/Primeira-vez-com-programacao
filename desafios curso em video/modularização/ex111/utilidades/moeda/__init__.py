def metade(n, formatado=False):
    if n > 0:
        metade = n / 2
        if formatado == True:
            metade = f'R${metade:.2f}'
        return metade
    else:
        return n

def dobro(n, formatado=False):
    dobro = n * 2
    if formatado == True:
        dobro = (f'R${dobro:.2f}')
    return dobro

def aumento(n, au, formatado=False):
    aumento = n * (1+(au / 100))
    if formatado == True:
        aumento = f'R${aumento:.2f}'
    return aumento

def diminue(n, di, formatado=False):
    a = n * (di / 100)
    diminue = n - a
    if formatado == True:
        diminue = f'R${diminue:.2f}'
    return diminue

def moeda(n):
    moeda = (f'R${n:.2f}')
    return moeda

def resumo(num, aume, dimi):
    print('=' * 35)
    print(' ' * 9 ,'RESUMO DO VALOR')
    print('=' * 35)
    print(f'Preço analizado:', f'{moeda(num):>15}')
    print(f'Dobro do preço:', f'{moeda(dobro(num)):>16}')
    print(f'Metade do preço:', f'{moeda(metade(num)):>15} ')
    print(f'{aume}% de aumento:', f'{moeda(aumento(num, aume)):>16}')
    print(f'{dimi}% de redução:', f'{moeda(diminue(num, dimi)):>16}')