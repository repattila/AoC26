import sys

def read_input(file_name: str) -> list[list[str]]:
    field: list[list[str]] = []

    with open(f"res/{file_name}", "r", encoding="utf-8") as file:
        for line in file:
            field.append(list(line.strip()))

    return field

def check_damaged(pos: tuple[int, int], field: list[list[str]]) -> str | None:
    available_specific_connections: list[str] = []
    available_wildcard_connections: list[str] = []
    (r, c) = pos

    if r - 1 >= 0:
        next_val = field[r - 1][c]
        if next_val in ['.', '|', 'F', '7']:
            available_wildcard_connections.append('up')
        
        if next_val in ['|', 'F', '7']:
            available_specific_connections.append("up")

    if r + 1 < len(field):
        next_val = field[r + 1][c]
        if next_val in ['.', '|', 'J', 'L']:
            available_wildcard_connections.append('down')
        
        if next_val in ['|', 'J', 'L']:
            available_specific_connections.append("down")

    if c - 1 >= 0:
        next_val = field[r][c - 1]
        if next_val in ['.', '-', 'F', 'L']:
            available_wildcard_connections.append("left")
        
        if next_val in ['-', 'F', 'L']:
            available_specific_connections.append("left")

    if c + 1 < len(field[r]):
        next_val = field[r][c + 1]
        if next_val in ['.', '-', 'J', '7']:
            available_wildcard_connections.append("right")
        
        if next_val in ['-', 'J', '7']:
            available_specific_connections.append("right")

    result: str | None = None
    match available_specific_connections:
        case ["up", "down"]:
            result =  '|'
        case ["up", "left"]:
            result =  'J'
        case ["up", "right"]:
            result =  'L'
        case ["down", "left"]:
            result =  '7'
        case ["down", "right"]:
            result =  'F'
        case ["left", "right"]:
            result =  '-'

    if result == None:
        match available_wildcard_connections:
            case ["up", "down"]:
                result =  '|'
            case ["up", "left"]:
                result =  'J'
            case ["up", "right"]:
                result =  'L'
            case ["down", "left"]:
                result =  '7'
            case ["down", "right"]:
                result =  'F'
            case ["left", "right"]:
                result =  '-'

    return result

def add_next_to_check(curr_elem: str, pos: tuple[int, int], to_check: list[tuple[int, int]]):
    (r, c) = pos
    match curr_elem:
        case '-':
            to_check.append((r, c - 1))
            to_check.append((r, c + 1))
        case '|':
            to_check.append((r - 1, c))
            to_check.append((r + 1, c))
        case 'L':
            to_check.append((r - 1, c))
            to_check.append((r, c + 1))
        case 'J':
            to_check.append((r - 1, c))
            to_check.append((r, c - 1))
        case '7':
            to_check.append((r + 1, c))
            to_check.append((r, c - 1))
        case 'F':
            to_check.append((r + 1, c))
            to_check.append((r, c + 1))

def get_elem_print_time(elem: str) -> int | None:
    match elem:
        case '-':
            return 3
        case '|':
            return 2
        case 'L':
            return 11
        case 'J':
            return 13
        case '7':
            return 7
        case 'F':
            return 5

def main():
    field = read_input("example3.txt")

    for r in range(len(field)):
        for c in range(len(field[r])):
            if field[r][c] == '.':
                elem_before_damage = check_damaged((r, c), field)
                if elem_before_damage != None:
                    field[r][c] = elem_before_damage

                    to_check: list[tuple[int, int]] = []
                    add_next_to_check(elem_before_damage, (r, c), to_check)

                    while len(to_check) > 0:
                        (n_r, n_c) = to_check.pop()
                        if field[n_r][n_c] == '.':
                            n_elem_before_damage = check_damaged((n_r, n_c), field)
                            if n_elem_before_damage != None:
                                field[n_r][n_c] = n_elem_before_damage
            
                                add_next_to_check(n_elem_before_damage, (n_r, n_c), to_check)

    for row in field:
        print(row)

    print_time: int = 0
    for r in range(len(field)):
        for c in range(len(field[r])):
            curr_elem = field[r][c]
            if curr_elem not in ['.', '#']:
                curr_print_time = get_elem_print_time(curr_elem)
                if curr_print_time != None:
                    print_time += (1 + r * 1 + c * 1000) * curr_print_time

    print(print_time)

if __name__ == "__main__":
    main()
