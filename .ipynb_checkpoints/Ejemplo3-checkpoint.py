import math
def calcular_area_cuadrados(pvalores):
 # pvalores recibe la referencia de números
 # El contenido del parámetro formal y actual se modifican
 i = 0
 tamanno = len(pvalores)
 while (i < tamanno):
  pvalores[i] = math.pow(pvalores[i], 2)
  i += 1

def imprimir_lista(pValores):
 i = 0
 tamanno = len(pValores)
 while (i < tamanno):
  print(f'{pValores[i]}')
  i += 1

numeros = [10, 25, 85, 100]
print("\nValores iniciales del lista: ")
# Se imprimen los valores iniciales del lista
imprimir_lista(numeros)
print("\n\nValores finales del lista: ")
# Al hacer el llamado se pasa la referencia del parámetro actual números
calcular_area_cuadrados(numeros)
# Se imprimen los valores finales del lista
imprimir_lista(numeros)

