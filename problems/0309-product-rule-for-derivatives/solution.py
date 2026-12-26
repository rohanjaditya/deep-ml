import numpy as np

def product_rule_derivative(f_coeffs: list, g_coeffs: list) -> list:
    """
    Compute the derivative of the product of two polynomials.
    
    Args:
        f_coeffs: Coefficients of polynomial f, where f_coeffs[i] is the coefficient of x^i
        g_coeffs: Coefficients of polynomial g, where g_coeffs[i] is the coefficient of x^i
    
    Returns:
        Coefficients of (f*g)' as a list of floats rounded to 4 decimal places
    """
    # Your code here
    if len(f_coeffs) == len(g_coeffs) == 1:
        return [0.0]

    from itertools import product
    from collections import defaultdict

    f = len(f_coeffs)
    g = len(g_coeffs)

    h = [
        (fi + gi, fv*gv)
        for ((fi, fv), (gi, gv)) in product(zip(range(f), f_coeffs), zip(range(g), g_coeffs))

    ]
    h_coeffs = defaultdict(int)
    for k, v in h:
        h_coeffs[k] += v
    
    return [round(k*v, 4) for k,v in h_coeffs.items() if k != 0]
