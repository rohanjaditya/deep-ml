def dice_statistics(n: int) -> tuple[float, float]:
    """
    Compute the expected value and variance of a fair n-sided die roll.

    Args:
        n (int): Number of sides of the die

    Returns:
        tuple: (expected_value, variance)
    """
    # Your code here
    import numpy as np
    X = np.arange(1, n+1)
    return np.mean(X), np.mean(X**2) - np.mean(X)**2