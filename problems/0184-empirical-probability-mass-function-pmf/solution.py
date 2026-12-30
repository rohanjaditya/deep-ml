def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    import numpy as np
    u, c = np.unique(samples, return_counts=True)
    return list(zip(u,c/len(samples)))