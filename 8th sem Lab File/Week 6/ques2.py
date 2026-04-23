import numpy as np
if __name__=="__main__":
    arr = np.arange(1,21)
    print(f"1D:{arr}\n2D:{arr.reshape((2,10))}\n3D:{arr.reshape((2,2,5))}")