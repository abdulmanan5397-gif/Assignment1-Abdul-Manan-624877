# C2 - Parallel Resistance: equivalent of resistors in parallel, 1/Req = 1/R1 + 1/R2 + ...


def parallel_resistance(resistors):
    reciprocal_total = 0
    for r in resistors:
        reciprocal_total = reciprocal_total + 1 / r
    return round(1 / reciprocal_total, 2)


print("parallel_resistance([10, 10]) ->", parallel_resistance([10, 10,30,20]))
print("parallel_resistance([100, 200, 300]) ->", parallel_resistance([100, 200, 300,400]))
