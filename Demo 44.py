import numpy as np
n1=np.array([1,2,4,6,7])
n2=np.array([6,7,8,9,10])
print("Array 1..")
print(n1)
print("Array 2")
print(n2)
print("Intersection of two arrays are")
print(np.intersect1d(n1,n2))