# funcoes.py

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
