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

                trees.add((x, y))

    print(trees)
    print("Part 1: ", squares)
