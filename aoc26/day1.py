from collections import Counter
import math

if __name__ == "__main__":

    with open(0) as data:
        puzzle_input = data.read().splitlines()

    ids = Counter(puzzle_input)

    print("Part 1: ", math.prod(int(id[0]) for id in (ids.most_common(3))))

    least_common = sorted(ids.items(), key=lambda item: (item[1], int(item[0])))[:3]
    print("Part 2: ", math.prod(int(id) for id, _ in least_common))