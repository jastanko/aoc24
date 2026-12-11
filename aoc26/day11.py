if __name__ == "__main__":

    with open(0) as data:
        puzzle_input = data.read().splitlines()

    acc = 2026
    for instr in puzzle_input:
        words = str.split(instr)

        if len(words) == 9:
            val = int(words[8])
            if words[7] == ">" and acc <= val:
                continue
            if words[7] == "<" and acc >= val:
                continue

        if words[3] == "+":
            acc += int(words[4])
        elif words[3] == "-":
            acc = int(words[2]) - acc

    print("Part 1: ", acc)
