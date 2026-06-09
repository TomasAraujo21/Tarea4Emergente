import numpy as np

BOUNDS = [(-10.0, 10.0)]
DIMENSIONS = 1
NAME = "y = sin²(x) / x"


def fitness(individual):
    x = individual[0]
    if abs(x) < 1e-10:
        return 0.0
    return (np.sin(x) ** 2) / x
