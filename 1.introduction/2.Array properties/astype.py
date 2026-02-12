#this .astype is basically use for convert the datatype 
import numpy as np
arr = np.array([1.2 , 3.4,5.6])
int_arr = arr.astype(int)
print(arr.astype(int)) #same

print(int_arr)
print(int_arr.dtype)
