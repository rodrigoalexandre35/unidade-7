
def calcular_media(lista):
    """Retorna a média dos números de uma lista"""
    return sum(lista) / len(lista) if lista else 0

def tabuada(numero):
    """Imprime a tabuada de um número até 10"""
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")

def maiores_que(lista, valor):
    """Retorna os elementos da lista que são maiores que 'valor'"""
    return [x for x in lista if x > valor]

def analisa_lista(lista):
    """Retorna um dicionário com soma, média, maior e menor valor da lista"""
    if not lista:  # caso a lista esteja vazia
        return {
            "soma": 0,
            "media": 0,
            "maior": None,
            "menor": None
        }

    return {
        "soma": sum(lista),
        "media": sum(lista) / len(lista),
        "maior": max(lista),
        "menor": min(lista)
    }
