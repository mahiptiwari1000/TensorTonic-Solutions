import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here

    array_A = np.asarray(A)
    n, m = array_A.shape

    T = np.zeros((m,n), dtype = array_A.dtype)
    for i in range(n):
        for j in range(m):
            T[j,i] = array_A[i,j]
    return T
        
