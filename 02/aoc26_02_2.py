import sys

# Targets and number each appears in the instruction list
targets: dict[int, int] = {}
targets_count = 0

with open("res/input.txt", "r", encoding="utf-8") as file:
    for char in file.readline():
        targets_count += 1

        target: int = 0
        match char:
            case 'r':
                target = 0
            case 'o':
                target = 1
            case 'y':
                target = 2
            case 'g':
                target = 3
            case 'b':
                target = 4
            case 'v':
                target = 5
            case _ as u:
                print(f"Unexpected target: {u}")
                sys.exit()
                
        target_count = targets.get(target)
        if target_count == None:
            targets[target] = 1
        else:
            targets[target] = target_count + 1

print(targets)

curr_pos: int = 0
all_steps_count: int = 0

for i in range(0, targets_count):
    for t in range(0, 6):
        curr_target_try = (curr_pos - t) % 6
        target_count = targets.get(curr_target_try)
        if target_count != None and target_count > 0:
            all_steps_count += (6 - t)

            targets[curr_target_try] = target_count - 1

            curr_pos = curr_target_try

            break
    else:
        print("Could not find an available target at step: {i}")
        sys.exit()

print(all_steps_count)
