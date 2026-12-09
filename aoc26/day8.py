
if __name__ == "__main__":
    seed = "fbgqtsvj"
    password_start = 1387 - 1
    password_length = 16

    buffer = list(seed)
    for step in range(1, password_start):
        i = step - 1
        letters = buffer[i:i + step]
        letters.reverse()
        buffer.extend(letters)
        # print(f"Step {step}: {buffer}")
        if len(buffer) > password_start + password_length:
            break
        
    print(f"Part 1: {"".join(buffer[password_start:password_start + password_length])}")