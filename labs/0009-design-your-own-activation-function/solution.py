# --- cell 1 ---
import numpy as np

def activation(x):
    result=[]
    if x.ndim==1:
        for num in x:
            if num<0:
                result.append(0.01*num)
            else:
                result.append(num)
        return result
    else:
        for l in x:
            result.append(activation(l))
            
    return np.array(result)