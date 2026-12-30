def classify(point, known_points, labels):
    # point: a new fruit, [size, redness]
    # known_points: fruits you already know, one [size, redness] each
    # labels: their names, e.g. "apple"
    # return the label of the known fruit it's most like
    import numpy as np
    dist = [
        np.linalg.norm([point[0]-f[0], point[1]-f[1]], 2)
        for f in known_points
    ]
    return labels[np.argmin(dist)]
