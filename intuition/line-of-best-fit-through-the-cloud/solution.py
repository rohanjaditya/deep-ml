def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    import numpy as np
    ys = np.array(ys)
    xs = np.array(xs)
    return (xs*ys).sum() / (xs**2).sum()
