import numpy as np
from collections import Counter, deque


def min_presses(toggles, counter: Counter):
    queue = deque((t, 1, counter.copy()) for t in toggles)

    # while queue:
    for _ in range(100):
        toggle, depth, counter = queue.popleft()
        should_extend = True
        for t in toggle:
            if counter[t] == 0:
                should_extend = False
                break
            counter[t] -= 1
        if counter.total() == 0:
            return depth
        # print(f"{toggle}{counter}")
        if should_extend:
            queue.extend((t, depth + 1, counter.copy()) for t in toggles)

    raise Exception("exceeded max range")


def get_toggles(buttons):
    toggles = 0
    for button in buttons:
        toggles += 2 ** int(button)
    return toggles


if __name__ == "__main__":

    with open(0) as data:
        puzzle_input = data.read().splitlines()

    total = 0
    for line in puzzle_input:
        machine = line.split()

        toggles = []
        for blist in machine[1:-1]:
            buttons = [int(n) for n in blist[1:-1].split(",")]
            toggles.append(buttons)
        print(toggles)

        clist = [int(c) for c in machine[-1][1:-1].split(",")]
        matrix = np.array(clist)
        counter = Counter()
        for i, c in enumerate(clist):
            counter[i] = c
        print(counter)

        total += min_presses(toggles, counter)

    print(total)
