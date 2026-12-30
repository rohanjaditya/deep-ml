def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    import numpy as np
    return np.array(matrix).mean(axis=int(mode=="row")).tolist()