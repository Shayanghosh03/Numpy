import numpy as np
n=np.array([12,34,55,78,90,23,45,66,77])
print(n)
print("Iterating...")
for a in n:
    print(a)

res=np.where(n==23)
print("Element 30 found at the following indexes:")
print(res)