import sys

regions: list[list[str]] = list()
def main():
    with open(f"res/input.txt", "r", encoding="utf-8") as file:
        region: list[str] = list()
        for line in file:
            if not line.strip():
                regions.append(region)
                region = list()
            else:
                region.append(line.strip())

    result = 1
    for region in regions:
        print(region)

        fields: list[list[list[str]]] = list()

        field_size = len(region) - 2
        curr_start = 1
        while curr_start < len(region[0]):
            field: list[list[str]] = list()
            for r in range(1, len(region) - 1):
                field.append(list(region[r][curr_start:curr_start + field_size]))

            fields.append(field)
            curr_start += field_size + 1

        steps_sum = 0
        for field in fields:
            for row in field:
                print(row)

            min_steps_needed = get_min_steps(field)
            print(min_steps_needed)
            if min_steps_needed != None:
                steps_sum += min_steps_needed

        result *= steps_sum

    print(result)

class Branch:
    last_step_num: int
    branch_start: tuple[int, int]

class Route:
    steps: list[tuple[int, int]]
    instructions: list[str]
    branches: list[Branch]

    def __init__(self) -> None:
        self.steps = list()
        self.branches = list()

def get_min_steps(field: list[list[str]]) -> int | None:
    start_pos = (-1, -1)
    goal_pos = (-1, -1)
    
    for r in range(len(field)):
        for c in range(len(field[r])):
            if field[r][c] == '@':
                start_pos = (r, c)
    
    route = Route()
    route.steps.append(start_pos)

    curr_min_steps = None
    curr_pos = start_pos
    
    has_unexplored = True
    while has_unexplored:
        has_next = True
        while has_next:
            has_next = False

            (r, c) = curr_pos

            if field[r][c] == 'S':
                curr_steps = len(route.steps) - 1
                if curr_min_steps == None or curr_steps < curr_min_steps:
                    curr_min_steps = curr_steps
            else:
                if c + 1 < len(field[r]) and (r, c + 1) not in route.steps and field[r][c + 1] in ['S', '.']:
                    has_next = True
                    curr_pos = (r, c + 1)
                    route.steps.append(curr_pos)

                if c - 1 >= 0 and (r, c - 1) not in route.steps and field[r][c - 1] in ['S', '.']:
                    if not has_next:
                        has_next = True
                        curr_pos = (r, c - 1)
                        route.steps.append(curr_pos)
                    else:
                        branch = Branch()
                        branch.branch_start = (r, c - 1)
                        branch.last_step_num = len(route.steps) - 1
                        route.branches.append(branch)

                if r - 1 >= 0 and (r - 1, c) not in route.steps and field[r - 1][c] in ['S', '.']:
                    if not has_next:
                        has_next = True
                        curr_pos = (r - 1, c)
                        route.steps.append(curr_pos)
                    else:
                        branch = Branch()
                        branch.branch_start = (r - 1, c)
                        branch.last_step_num = len(route.steps) - 1
                        route.branches.append(branch)

                if r + 1 < len(field) and (r + 1, c) not in route.steps and field[r + 1][c] in ['S', '.']:
                    if not has_next:
                        has_next = True
                        curr_pos = (r + 1, c)
                        route.steps.append(curr_pos)
                    else:
                        branch = Branch()
                        branch.branch_start = (r + 1, c)
                        branch.last_step_num = len(route.steps) - 1
                        route.branches.append(branch)
                
        if route.branches:
            next_branch = route.branches.pop()
            route.steps = route.steps[:next_branch.last_step_num]
            route.steps.append(next_branch.branch_start)

            curr_pos = next_branch.branch_start
        else:
            has_unexplored = False

    return(curr_min_steps)


if __name__ == "__main__":
    main()
