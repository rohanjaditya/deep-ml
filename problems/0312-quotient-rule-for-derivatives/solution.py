import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    def derivative(coeffs):
        return [
            c * p
            for c, p in zip(coeffs, range(len(coeffs))[::-1])
        ][:-1]
    
    def eval(coeffs, val):
        if len(coeffs) == 0:
            return 0
        return sum([
            c * val**p
            for c, p in zip(coeffs, range(len(coeffs))[::-1])
        ])

    dg = derivative(g_coeffs)
    dh = derivative(h_coeffs)
    
    den = eval(h_coeffs, x) ** 2
    num = eval(dg, x) * eval(h_coeffs, x) - eval(dh, x) * eval(g_coeffs, x)

    return num / den