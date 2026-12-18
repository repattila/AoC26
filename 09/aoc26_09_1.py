import sys

def read_input(file_name: str) -> list[list[str]]:
    field: list[list[str]] = []

    with open(f"res/{file_name}", "r", encoding="utf-8") as file:
        for line in file:
            field.append(list(line.strip()))

    return field

def check_damaged(pos: tuple[int, int], field: list[list[str]]) -> str | None:
    available_connections: list[str] = []

    if pos[0] - 1 >= 0 and field[pos[0] - 1][pos[1]] in ['.', '|', 'F', '7']:
        available_connections.append("up")

    if pos[0] + 1 < len(field) and field[pos[0] + 1][pos[1]] in ['.', '|', 'J', 'L']:
        available_connections.append("down")

    if pos[1] - 1 >= 0 and field[pos[0]][pos[1] - 1] in ['.', '-', 'F', 'L']:
        available_connections.append("left")

    if pos[1] + 1 < len(field[pos[0]]) and field[pos[0]][pos[1] + 1] in ['.', '-', 'J', '7']:
        available_connections.append("right")

    match available_connections:
        case ["up", "down"]:
            return '|'
        case ["up", "left"]:
            return 'J'
        case ["up", "right"]:
            return 'L'
        case ["down", "left"]:
            return '7'
        case ["down", "right"]:
            return 'F'
        case ["left", "right"]:
            return '-'
        case _:
            return None

def main():
    field = read_input("example1.txt")

    for r in range(len(field)):
        for c in range(len(field[r])):
            if field[r][c] == '.':
                elem_before_damage = check_damaged((r, c), field)
                if elem_before_damage != None:
                    field[r][c] = elem_before_damage

    for row in field:
        print(row)

if __name__ == "__main__":
    main()
