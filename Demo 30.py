import numpy as np
n1=np.array([12,34,56,78])
n2=np.array([34,56,7,89,90])
print(n1)
print(n2)
print("N1 Array")
for a in n1:
    print(a)
print("N2 Array")
for a in n2:
    print(a)
resarr=np.concatenate((n1,n2))
print(resarr)