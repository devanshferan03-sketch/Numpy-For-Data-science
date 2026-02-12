"""
np.insert(array , index , value , asix = None)
array = original array
index -
vlaue-
axis -

axis = 0 , insert data un row wise in 2d 
axis = 1 , coloum wise
 
"""
import numpy as np
arr = np.array([10 , 20 ,30 , 40 ,50,60])
print(arr)
new_arr = np.insert(arr , 2 , 100 ) 
print(new_arr)
