import numpy as np

arr_2d = np.array([[1,2,3],
                  [4,5,6],
                  [12,45,67]])

print(arr_2d)

new_arr = np.insert(arr_2d, 1, [8,9,10], axis=1)
print(new_arr)