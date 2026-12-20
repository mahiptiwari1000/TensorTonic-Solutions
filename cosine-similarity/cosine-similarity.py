import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    ans = 0.0
    array_a = np.asarray(a, dtype=float)
    array_b = np.asarray(b, dtype=float)

    numerator = float(np.dot(array_a, array_b))

    euclidean_norm_a = np.linalg.norm(np.array(array_a))
    euclidean_norm_b = np.linalg.norm(np.array(array_b))

    if euclidean_norm_a == 0 or euclidean_norm_b == 0:
        return 0

    ans = numerator/(euclidean_norm_a * euclidean_norm_b)

    return ans