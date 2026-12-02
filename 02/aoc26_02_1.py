targets: list[int] = []

with open("res/input.txt", "r", encoding="utf-8") as file:
    for char in file.readline():
        match char:
            case 'r':
                targets.append(0 + 6)
            case 'o':
                targets.append(1 + 6)
            case 'y':
                targets.append(2 + 6)
            case 'g':
                targets.append(3 + 6)
            case 'b':
                targets.append(4 + 6)
            case 'v':
                targets.append(5 + 6)

curr_pos: int = 0
all_steps_count: int = 0

for target in targets:
    steps_count = (target - curr_pos) % 6
    if steps_count == 0:
        steps_count = 6
    all_steps_count += steps_count

    curr_pos = target % 6

print(all_steps_count)
