import numpy as np
n1=np.array([15,23,35,67,89])
n2=np.array([24,56,33,90,56])
print("Array1=\n",n1)
print("Array2=\n",n2)

resarr1=np.sum([n1,n2],axis=0)
resarr2=np.sum([n1,n2],axis=1)
print("Column wise Sum is..")
print(resarr1)
print("Row wise Sum is..")
print(resarr2)