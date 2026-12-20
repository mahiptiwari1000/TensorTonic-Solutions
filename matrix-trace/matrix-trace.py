import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here

    A_array = np.asarray(A, dtype=float)

    n = A_array.shape[0]
    m = A_array.shape[1]

    sum = 0.0

    for i in range(0,n):
        for j in range(0,m):
            if(i == j):
                sum += A_array[i][j]

    return sum