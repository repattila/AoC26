field: list[list[bool]] = []

with open("res/input.txt", "r", encoding="utf-8") as file:
    for line in file:
        row: list[bool] = []
        for char in line:
            match char:
                case '#':
                    row.append(True)
                case '.':
                    row.append(False)

        field.append(row)

print(field)

squares_num: int = 0

row_num: int = len(field)
for r in range(len(field)):
    for c_l in range(len(field[r]) - 1):
        if field[r][c_l]:
            for c_r in range(c_l+1, len(field[r])):
                if field[r][c_r]:
                    side_len = c_r - c_l

                    bottom_row: int = r + side_len
                    if bottom_row < row_num and field[bottom_row][c_l] and field[bottom_row][c_r]:
                        squares_num += 1

print(squares_num)
