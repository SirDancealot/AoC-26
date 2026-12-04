options = [ # Unknown = "?"
    "r",
    "o",
    "y",
    "g",
    "b",
    "v"
]

def equals_ignore_unknown(a: str, b: str) -> bool:
    return all(pair[0] == pair[1] or pair[0] == "?" or pair[1] == "?" for pair in zip(a, b))

def check_guess(guess: str, target: str) -> bool:
    if len(guess) >= len(target):
        return equals_ignore_unknown(guess, target)
    if len(guess) < len(target):
        new_guess = []
        for i in range(len(guess)):
            new_guess.append(guess[i] if guess[i] != "?" else target[i])
        guess = ''.join(new_guess)
        return equals_ignore_unknown(guess, target) and check_guess(guess, target[len(guess):]) # TODO update guess


total_length = 0
with open("./04/input.txt") as file:
    lines = (line.strip() for line in file.readlines() if line != "")
    for line in lines:
        for _len in range(1, len(line)+1):
            if check_guess(line[:_len], line):
                total_length += _len
                break
print("part 1:", total_length)

total_length = 0
with open("./04/input.txt") as file:
    line = "".join(line.strip() for line in file.readlines() if line != "")
    # for line in lines:
    for _len in range(1, len(line)+1):
        if check_guess(line[:_len], line):
            total_length += _len
            break
print("part 2:", total_length)