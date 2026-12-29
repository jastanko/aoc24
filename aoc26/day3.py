from itertools import combinations

if __name__ == "__main__":

    with open(0) as data:
        puzzle_input = data.read().splitlines()

    squares = 0
    trees = set()

    max = len(puzzle_input)
    for y, row in enumerate(puzzle_input):
        for x, c in enumerate(row):
            if c == "#":
                for d, cc in enumerate(row[x+1:]):
                    delta = d + 1
                    if cc == "#" and y + delta < max and x + delta < max:
                        # print(f"({x},{y})-({x+delta},{y+delta} {puzzle_input[y+delta][x]} {puzzle_input[y+delta][x+delta]})")
                        if puzzle_input[y+delta][x] == "#" and puzzle_input[y+delta][x+delta] == "#":
                            squares += 1
                            # print(f"found square: ({x},{y})-({x+delta},{y+delta})")

                trees.add((x, max - y))

    print("Part 1: ", squares)

    squares = 0
    edges = combinations(trees, 2)
    for edge in edges:
        a, b = edge
        if a[1] < b[1]:
            a, b = b, a
        xa, ya = a
        xb, yb = b
        if xa >= xb and ya > yb:
            xd = xa - xb
            yd = ya - yb
            c = (xa - yd, ya + xd)
            d = (xb - yd, yb + xd)
            # print(f"test square: {a} {b} {c} {d}")
            if c in trees and d in trees:
                # print(f"found square: {a} {b} {c} {d}")
                squares += 1
            
    print("Part 2: ", squares)
