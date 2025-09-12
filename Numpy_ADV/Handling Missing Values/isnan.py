import numpy as np
arr = np.array([1,2,3,np.nan,5,6,np.nan,7])

print(np.isnan(arr))

# not compare directly
print(np.nan == np.nan)