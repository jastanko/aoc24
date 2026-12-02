def distance(color, instr):
    waypoints = "roygbvroygbv"
    at = waypoints.find(color)
    next = waypoints.find(instr, at + 1)
    # print(f"at:{at} next:{next}")
    return next - at

def total_distance(input):
    color = "r"
    total = 0
    for inst in input:
        total += distance(color, inst)
        color = inst
    return total

if __name__ == "__main__":

    with open(0) as data:
        puzzle_input = data.read().strip()

    print(f"Part 1: {total_distance(puzzle_input)}")
    print(f"Part 2: {total_distance(sorted(puzzle_input, key=lambda c: "rvbgyo".find(c)))}")