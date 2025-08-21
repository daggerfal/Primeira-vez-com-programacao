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

print(metade(10, True))