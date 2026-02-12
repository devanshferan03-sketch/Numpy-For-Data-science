"""
np.delete(array ,index , axis = None)
axis none means flatten array
"""
import numpy as np
arr = np.array([10 ,20,30,40,50,60])
print(arr)
new_arr = np.delete(arr , 0)
print(new_arr)