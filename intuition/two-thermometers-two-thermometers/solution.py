def best_guess(readings, wobbles):
    # readings: what each thermometer says, in degrees
    # wobbles: how much each one typically misses by
    # return one best estimate of the temperature
    import numpy as np
    w = 1 / np.array(wobbles) ** 2
    return sum(np.array(readings) * w / sum(w))
