import sys

def main():
    seed: str = ""
    pw_start: int = 0
    pw_len: int = 0

    with open(f"res/input.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
        match lines[0].strip().split(": "):
            case [_, s]:
                seed = s
            case _:
                print(f"First line has an incorrect format: {lines[0]}")

        match lines[1].strip().split(": "):
            case [_, pws]:
                pw_start = int(pws)
            case _:
                print(f"Second line has an incorrect format: {lines[1]}")

        match lines[2].strip().split(": "):
            case [_, pwl]:
                pw_len = int(pwl)
            case _:
                print(f"Third line has an incorrect format: {lines[2]}")

    curr_gen_pw: str = seed
    curr_step: int = 1
    while len(curr_gen_pw) < pw_start + pw_len:
        start = curr_step - 1
        end = start + curr_step

        curr_gen_pw += ''.join(reversed(curr_gen_pw[start:end]))
        curr_step += 1

    print(curr_gen_pw[pw_start - 1:pw_start - 1 + pw_len])

if __name__ == "__main__":
    main()
