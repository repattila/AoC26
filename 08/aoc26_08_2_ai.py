from math import isqrt

def char_at(seed: str, p: int) -> str:
    """Return the character at 0-based position p of the infinite sequence."""
    n = len(seed)
    while p >= n:
        # Find the step i whose appended block contains position p
        i = (isqrt(8 * (p - n) + 1) - 1) // 2
        block_start = n + i * (i + 1) // 2
        # Jump back to the position this character was copied from
        p = 2 * i - (p - block_start)
    return seed[p]

def read_value(line: str) -> str:
    _, sep, value = line.strip().partition(": ")
    if not sep:
        raise ValueError(f"Line has an incorrect format: {line!r}")
    return value

def main():
    with open("res/input.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    seed = read_value(lines[0])
    pw_start = 100_000_000_000_000 + int(read_value(lines[1]))
    pw_len = int(read_value(lines[2]))

    if len(seed) < 2:
        raise ValueError("The seed must have at least 2 characters")

    first = pw_start - 1  # same offset as in your original slice
    print("".join(char_at(seed, p) for p in range(first, first + pw_len)))

if __name__ == "__main__":
    main()
