def llenarlista (ListaNumeros):
 i = 0
 tamanolista = int(input(("Digite el tamaño del lista: ")))
 while (i < tamanolista):
  numero = int(input(f"Digite el número de la posición {i + 1} : "))
  ListaNumeros.append(numero)
  i += 1

def contarPositivos(ListaNumeros):
 i = 0
 contPos = 0
 tamano = len(ListaNumeros)
 while (i < tamano):
  if(ListaNumeros[i]>0):
   contPos+=1
  i += 1
 return contPos

def contarNegativos(ListaNumeros):
 i = 0
 contNeg = 0
 tamano = len(ListaNumeros)
 while (i < tamano):
  if(ListaNumeros[i]<0):
   contNeg+=1
  i += 1
 return contNeg

def contarCeros(ListaNumeros):
 i = 0
 contCeros = 0
 tamano = len(ListaNumeros)
 while (i < tamano):
  if(ListaNumeros[i]==0):
   contCeros+=1
  i += 1
 return contCeros 

numeros = []
llenarlista(numeros) # Llama al procedimiento que lee el lista.
contPos = contarPositivos(numeros)
contNeg = contarNegativos(numeros)
contCeros = contarCeros(numeros)
print(contPos)
print(contNeg)
print(contCeros)

