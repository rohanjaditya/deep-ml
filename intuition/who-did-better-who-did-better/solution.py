def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    import numpy as np
    m = np.mean(class_scores)
    s = np.std(class_scores)
    return (score - m) / s
