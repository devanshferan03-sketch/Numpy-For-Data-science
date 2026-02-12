# Create a NumPy array of shape (3,4) with numbers from 1 to 12.

# Find its shape, size, and ndim.

# Check its dtype.



import numpy as np
arr = np.arange(1,13).reshape(3,4)
print(arr)

# you can aslo write like 
# import numpy as np

# arr = np.array([[1, 2, 3, 4],
#                 [5, 6, 7, 8],
#                 [9, 10, 11, 12]])

# print(arr)

print("shape :" ,arr.shape)
print("Size :" , arr.size)
print("Dimensions :" , arr.ndim)
print("Data type :", arr.dtype)