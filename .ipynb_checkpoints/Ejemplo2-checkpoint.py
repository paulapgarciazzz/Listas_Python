import math
def calcular_area_cuadrado(pvalor):
 # pvalor recibe la copia de numero y se modifica el valor del parámetro formal
 pvalor = math.pow(pvalor, 2)
 return pvalor
# Flujo principal
numero = 25
resultado = 0
print(f'Valor inicial del número: {numero}')
# Al hacer el llamado se crea la copia del parámetro actual número
resultado = calcular_area_cuadrado(numero)
# Se imprime el valor de número después del llamado
print(f'Valor final del número: {numero}')
# Se imprime el resultado final de la operación
print(f'Resultado de la operación: {resultado}')
