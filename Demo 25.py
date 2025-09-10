import numpy as np
n=np.array([1,34,56,23,6,45])
print(n)

#Reshape
resarr=n.reshape(2,3)
print("Reshaped array =\n",resarr)
print(resarr.ndim)