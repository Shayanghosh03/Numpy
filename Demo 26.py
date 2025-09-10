import numpy as np
n=np.array([[[11,23,43],[34,56,78]],[[12,34,56],[89,77,45]]])
print(n)
print(n.ndim)

#Flattening 3D array to 1D array
resarr=n.reshape(-1)
print("Reshape to 1D array=\n",resarr)
print(resarr.ndim)