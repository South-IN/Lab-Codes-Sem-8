import numpy as np
if __name__=="__main__":
    arr = np.random.randint(1,100,10)
    max = float("-inf")
    min = float("inf")
    print(arr)
    for n in arr:
        if n>max:
            max = n
        if n<min:
            min = n
    print(max,min)