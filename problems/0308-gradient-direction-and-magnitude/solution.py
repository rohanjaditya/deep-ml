import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here
    m = np.linalg.norm(gradient, 2)
    d = (np.array(gradient) / m).tolist() if m !=0 else [0.0] * len(gradient)
    return {
        "magnitude": m,
        "direction": d,
        "descent_direction": [-x for x in d]
    }