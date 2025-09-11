import numpy as np
# array[start:stop:step]
arr = np.array([10,20,30,40,50,60])

print(arr[0:5:1])
print(arr[0:6:2])
print(arr[::3])
print(arr[::-1]) #reverce