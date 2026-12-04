def min_instr(barcode: str) -> int:
    for n in range(1, len(barcode)):
        instructions = list(barcode[0:n])
        valid = True
        for i, c in enumerate(barcode):    
            j = i % len(instructions)

            if c != "?":
                if instructions[j] == "?":
                    instructions[j] = c
                elif c != instructions[j]:
                    valid = False
                    break

        if valid:
            return len(instructions)

    return len(barcode)
        

if __name__ == "__main__":

    with open(0) as data:
        puzzle_input = data.read().splitlines()

    total = 0
    bigcode = list()
    for barcode in puzzle_input:
        total += min_instr(barcode.strip())
        bigcode.append(barcode.strip())

    print("Part 1: ", total)
    print("Part 2: ", min_instr("".join(bigcode)))
