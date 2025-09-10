import numpy as np
n1=np.array([12,45,22,34,90])
n2=np.array([45,22,12,90,66])
print("Array 1...")
print(n1)
print("array 2...")
print(n2)
print("Inter section between array1 and array2...\n",np.intersect1d(n1,n2))