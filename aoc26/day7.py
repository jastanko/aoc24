import numpy as np
from numpy import typing as npt

import functools

loc_inst = dict()

def midpoint(a: npt.NDArray[np.float64], b: npt.NDArray[np.float64]):
    return a + 0.5 * (b - a)

def get_loc(coords: str):
    x, y = coords.split(",")
    return np.array([int(x), int(y)])

@functools.cache
def find_loc(label):
    inst = loc_inst[label]
    if inst[0] == "at":
        return get_loc(inst[1])
    if inst[0] == "between":
        return midpoint(find_loc(inst[1]), find_loc(inst[3]))
    return get_loc(inst[0]) + find_loc(inst[2])

if __name__ == "__main__":

    with open(0) as data:
        puzzle_input = data.read().splitlines()

    for line in puzzle_input:
        inst = line.split()
        loc_inst[inst[0]] = inst[2:]

    x, y = find_loc("SHOVEL")
    print(f"Part 1: {x},{y}")

    x, y = find_loc("X")
    print(f"Part 2: {x},{y}")    