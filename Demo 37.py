import numpy as np
n=np.array([1,2,3,4,5,6])
print(n)
print("Iterating array..")
for a in n:
    print(a)
resarr=np.array_split(n,2)
print(resarr)
print("Iterating array...")
for a in resarr:
    print(a)
print("Access Splitted array individually")
print("Array 1=\n",resarr[0])
print("Array 2=\n",resarr[1])