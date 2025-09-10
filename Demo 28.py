import numpy as np
n=np.array([[5,10,15],[23,45,67],[78,65,33]])
print(n)
#Iterate
for a in n:
    print(a)
print("Type=",type(n))
print("Dimention=",n.ndim)
print("Data type",n.dtype)
