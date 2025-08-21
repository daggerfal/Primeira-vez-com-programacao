def metade(n):
    if n > 0:
        metade = n / 2
        return metade
    else:
        return n

def dobro(n):
    dobro = n * 2
    return dobro

def aumento(n, au):
    aumento = n * (1+(au / 100))
    return aumento

def diminue(n, di):
    a = n * (di / 100)
    diminue = n - a
    return diminue

def moeda(n):
    moeda = (f'R${n:.2f}')
    return moeda