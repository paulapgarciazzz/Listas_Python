import numpy as np
x = np.array([81, 35, 72, 50, 67, 8, 101, 22, 96, 13])
# invertir
#print(np.flip(x))
# minimo
print(np.amin(x))
# maximo
print(np.amax(x))
print('Nuevo valor',np.insert(x, 0, 5))
print(np.append(x,[1,2,3]))
#print('Nuevo valor',np.delete(x,[2]))



print('valor',x[0])

def minLista(x):
  min=x[0]
  cont=1
  while(cont<len(x)):
    if(x[cont]<min):
      min=x[cont]  
    cont +=1
  return min

def maxLista(x):
  max=x[0]
  cont=1
  while(cont<len(x)):
    if(x[cont]>max):
      max=x[cont]  
    cont +=1
  return max


