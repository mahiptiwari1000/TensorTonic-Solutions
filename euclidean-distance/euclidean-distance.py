import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    x_array = np.asarray(x)
    y_array = np.asarray(y)

    disp = x_array - y_array

    ans = float(np.sqrt(np.sum(disp ** 2)))

    return ans