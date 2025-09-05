import random as r
import numpy as np
x= np.random.randint(1, 100, (5,5));y=x
def f():
    return y
if __name__=="__main__":
    for k in x :
        for i in k:
            print(i,end=" ")
        print()
    print("Maximum value :",np.max(x))
    print("Mean of Data Set :",np.mean(x))
    print("Median of Data Set :",np.median(x))
    values, counts = np.unique(x, return_counts=True)
    max_index = np.argmax(counts)
    mode = values[max_index]
    print("Mode of Data Set :",mode)
    x=x/100
    print("Normalisation done")
    x=x.reshape(1,25)
    print("Array Reshaped ")
    x=np.sort(x)
    print("Sorting Done")
    for k in x :
        for i in k:
            print(i,end=",")
        print()

