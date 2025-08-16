import numpy as np
x = np.array([81, 35, 72, 50, 67, 8, 101, 22, 96, 13])
a = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
index = [2, 3, 6]
new_a = np.delete(x, index)
print(new_a) #Prints `[1, 2, 5, 6, 8, 9]`
