"""
reshape(rows , coloum) specify the new shape
if dimensions match then you can reshape
"""
import numpy as np
arr = np.array([1,2,3,4,5,6])
reshaped_arr = arr.reshape(2,3)
print(reshaped_arr)
