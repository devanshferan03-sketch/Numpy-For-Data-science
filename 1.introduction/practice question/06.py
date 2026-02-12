#this is combined challenge
# Create an array with values from 50 to 100.

# Convert it into shape (5, 10).

# Find the maximum element in each row.

# Find the minimum element in each column.

# Convert all elements into float type.
import numpy as np
arr = np.arange(50,101)
print(arr)
arr2 = np.arange(50,100)
print(arr2.reshape(5,10))
arr2 = np.arange(50,100).reshape(5,10)
print(np.max(arr2 , axis =1))
print(np.min(arr2 , axis = 0))
print(arr2.dtype)
arr2 = arr2.astype(float)
print(arr2)
print(arr2.dtype)


