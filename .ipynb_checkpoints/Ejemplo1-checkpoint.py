def pasoPorValor(pvalor):
    pvalor *=10
    print('Dentro de la función',pvalor) 
    return pvalor

valor = 10
valor = pasoPorValor(valor)
print('Fuera de la función',valor)
valor = 100
valor = pasoPorValor(valor)
print('Fuera de la función',valor)

