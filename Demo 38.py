import numpy as np
n=np.array([[12,34,56,67],[23,45,67,33]])
print(n)
print("Iterating array..")
for a in n:
    print(a)
resarr=np.array_split(n,2)
print(resarr)
print("Iterating array...")
for a in resarr:
    print(a)
print("Array 1=\n",resarr[0])
print("Array 2=\n",resarr[1])