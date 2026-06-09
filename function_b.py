import numpy as np

BOUNDS = [(-10.0, 10.0), (-10.0, 10.0)]
DIMENSIONS = 2
NAME = "z = 20 + x - 10·cos(2πx) + y - 10·cos(2πy)"


def fitness(individual):
    x, y = individual[0], individual[1]
    return 20 + x - 10 * np.cos(2 * np.pi * x) + y - 10 * np.cos(2 * np.pi * y)
