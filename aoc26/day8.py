from collections import deque

if __name__ == "__main__":
    seed = "fbgqtsvj"
    password_start = 1387
    password_length = 16

    password = list()
    buffer = deque(seed)
    for step in range(1,password_start):
        letters = buffer.index()
        for i in range(1, step):
            letters.append(buffer.popleft())
        letters.reverse()
        buffer.extend(letters)
        print(f"Step {step}: {buffer}")
        password_start -= 1
        if password_start <= 0:
            password.append(buffer[0])
        if password_start + password_length < 0:
            break
        
    print(f"Part 1: {"".join(password)}")