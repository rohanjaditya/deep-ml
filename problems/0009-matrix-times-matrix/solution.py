def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b):
        return -1
    
    bT = [list(x) for x in zip(*b)]
    return [
        [
            sum(a_r[i] * bT[j][i] for i in range(len(a_r)))
            for j in range(len(bT))
        ]
        for a_r in a
    ]