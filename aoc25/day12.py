if __name__ == "__main__":

    with open(0) as data:
        puzzle_input = data.read().rstrip().split("\n\n")

    for section in puzzle_input[:-1]:
        for line in section.splitlines()[1:]:
            print(line)

    for line in puzzle_input[-1].splitlines():
        dims, shapes = line.split(":")
        x, y = map(int, dims.split("x"))
        sindex = list(map(int, shapes.split()))
        print(f"{x}x{y}: {sindex}")
