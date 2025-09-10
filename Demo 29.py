import numpy as np
n=np.array([[[12,34,55],[23,45,66]],[[23,56,78],[33,44,67]]])
print(n)
#Iterate
for a in n:
    print("Each Matrix 2D")
    print(a)
print("Type=",type(n))
print("Dimention",n.ndim)
print("Data type=",n.dtype)