import numpy as np
n=np.array([[1,22,35,48,5],[12,34,67,8,23],[22,55,77,88,99]])
print(n)
print("iterating 2D array...")
for a in n:
    print(a)
print("Minimum value=",n.min())
print("\nMinimum value with axis 0 (Vertical Axis)=",n.min(axis=0))
print("\nMinimum value with axis 1 (Horizontal Axis)=",n.min(axis=1))
