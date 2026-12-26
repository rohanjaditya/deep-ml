import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    """
    Compute the specified norm of the input array.

    'l1', 'l2' and 'linf' are entrywise norms and accept a 1D or 2D array.
    'frobenius' is a matrix norm and must raise a ValueError if arr is not 2D.

    Args:
        arr: Input numpy array (1D or 2D)
        norm_type: Type of norm ('l1', 'l2', 'linf', or 'frobenius')

    Returns:
        The computed norm as a float
    """
    match norm_type:
        case "l1":
            return np.abs(arr).sum()
        case "l2":
            return np.sqrt(np.abs(arr**2).sum())
        case "linf":
            return np.abs(arr).max()
        case "frobenius":
            if arr.ndim != 2:
                raise ValueError("Array must be 2D for 'frobenius' norm_type")
            return np.sqrt(np.abs(arr**2).sum())
        case _:
            raise ValueError("Invalid norm_type")
