import numpy as np

def oddness(value, readings):
    # value: one reading to judge
    # readings: every sensor's reading, value included
    # return how unusual value is (0 = typical)
    x = [v for v in readings if v != value]
    return (value - np.mean(x)) / np.std(x)
