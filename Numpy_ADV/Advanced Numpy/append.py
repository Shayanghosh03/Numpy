import numpy as np

arr = np.array([10,20,30,40,50,60,70,80,90])
print(arr)
new_arr = np.append(arr,[45,67,89], axis=0)
print(new_arr)