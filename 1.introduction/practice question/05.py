##this is aggregation Functions Qiuestions
# Create a 2D array:

# arr = np.array([[5, 10, 15], [20, 25, 30]])


# Find:

# np.sum(arr)

# np.mean(arr)

# np.max(arr) and np.min(arr)

# Row-wise sum (np.sum(arr, axis=1))

# Column-wise mean (np.mean(arr, axis=0))


import numpy as np
arr = np.array([[5,10,15],
               [20,25,30]])
print(arr)
print(np.sum(arr))
print(np.mean(arr))
print(np.max(arr))
print(np.min(arr))
print(np.sum(arr,axis = 1))
print(np.mean(arr , axis = 0 ))