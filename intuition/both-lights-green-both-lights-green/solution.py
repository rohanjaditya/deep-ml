def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    import numpy as np
    return (np.array(log).sum(axis=1) == 2).sum() / len(log)
