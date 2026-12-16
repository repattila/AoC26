import sys

def main():
    seed: str = ""
    pw_start: int = 100000000000000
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
                pw_start += int(pws)
            case _:
                print(f"Second line has an incorrect format: {lines[1]}")

        match lines[2].strip().split(": "):
            case [_, pwl]:
                pw_len = int(pwl)
            case _:
                print(f"Third line has an incorrect format: {lines[2]}")

    gen_req_len = pw_start + pw_len
    curr_gen_pw: str = seed
    curr_step: int = 0
    while len(curr_gen_pw) + curr_step < gen_req_len:
        print(len(curr_gen_pw))
        curr_gen_pw = curr_gen_pw[1:] + curr_gen_pw[curr_step::-1]
        curr_step += 1

    print(curr_gen_pw[pw_start - curr_step - 1:pw_start - curr_step - 1 + pw_len])

if __name__ == "__main__":
    main()
