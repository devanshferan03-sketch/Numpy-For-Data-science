#np.isinf() 10*1000 it is big number or we can say infinite

#1/0 this is also a big number
import  numpy as np
arr = np.array([1,2,np.inf , 4 ,-np.inf , 6 ])
print(np.isinf(arr))#return true at plce of np.inf and -np.inf

