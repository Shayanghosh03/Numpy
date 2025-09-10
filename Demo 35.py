import numpy as np
n1=np.array([5,10,20,30])
n2=np.array([23,4,5,78])
print("N1 array")
for a in n1:
    print(a)
print("N2 array")
for a in n2:
    print(a)
resarr=np.column_stack((n1,n2))
print(resarr)