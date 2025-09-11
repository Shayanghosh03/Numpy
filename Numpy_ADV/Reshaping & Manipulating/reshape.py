import numpy as np
# array.reshape()
# if dimentions match, its does't create copy it's return the view 
"""
[1,2,3,4]
after
[[1 2
3 4]]
"""

arr = np.array([10,20,30,40])
reshape_arr = arr.reshape(2,2)
print(reshape_arr)