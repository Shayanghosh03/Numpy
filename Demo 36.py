import numpy as np
n=np.array([1,2,3,4,5,6])
print(n)
print("Iterating Array")
for a in n:
    print(a)

resarr=np.array_split(n,2)
print("Array after splitting i.e. return 2 arrays")
for a in resarr:
    print(a)
