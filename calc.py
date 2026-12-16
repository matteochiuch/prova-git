def somma(a, b):
    """Restituisce la somma di a e b."""
    return a + b


def sottrai(a, b):
    return a - b


def moltiplica(a, b):
    return a * b


def media(valori):
    if not valori:
        return 0
    return sum(valori) / len(valori)
