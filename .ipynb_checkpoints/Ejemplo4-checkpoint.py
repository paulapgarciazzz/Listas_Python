def llenarlista (pNumeros):
 i = 0
 tamanolista = int(input(("Digite el tamaño del lista: ")))
 while (i < tamanolista):
  numero = int(input(f"Digite el número de la posición {i + 1} : "))
  pNumeros.append(numero)
  i += 1

def calcularPromedio(pNumeros):
 i = 0
 promedio = 0
 sumaTotal = 0
 tamanno = len(pNumeros)
 while (i < tamanno):
  sumaTotal += pNumeros[i]
  i += 1
 promedio = sumaTotal / tamanno
 return promedio

numeros = []
llenarlista(numeros) # Llama al procedimiento que lee el lista.
promedio = calcularPromedio(numeros); # Se calcula el promedio
print(f"El promedio del lista es: {promedio}")
