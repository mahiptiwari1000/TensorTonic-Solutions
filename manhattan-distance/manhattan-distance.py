import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here

    x_array = np.asarray(x)
    y_array = np.asarray(y)

    diff = 0.0
    diff = x_array - y_array

    sum = np.sum(abs(diff))

    return sum
    