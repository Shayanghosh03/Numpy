import numpy as np

# np.nan_to_num(array,nan=value) default - 0

arr = np.array([1,2,np.nan,3,4,np.nan,6])

print(np.isnan(arr))

clean_arr = np.nan_to_num(arr,nan=100)
print(clean_arr)