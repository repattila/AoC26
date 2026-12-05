
def solve_03_2(input_file_name: str) -> int:
    field: list[list[bool]] = []

    with open("res/" + input_file_name, "r", encoding="utf-8") as file:
        for line in file:
            row: list[bool] = []
            for char in line:
                match char:
                    case '#':
                        row.append(True)
                    case '.':
                        row.append(False)

            field.append(row)

    squares_num: int = 0
    row_num: int = len(field)
    col_num: int = len(field[0])

    for r_l in range(len(field) - 1):
        for c_l in range(len(field[r_l]) - 1):
            if field[r_l][c_l]:
                print(f"Top left: {r_l},{c_l}")
                for r_r in range(r_l, len(field)):
                    for c_r in range(c_l+1, len(field[r_r])):
                        if field[r_r][c_r]:
                            print(f"Top right: {r_r},{c_r}")

                            side_len = c_r - c_l
                            lean_dir = 0
                            
                            if side_len == 0:
                                continue
                            elif side_len < 0:
                                side_len *= -1
                                lean_dir = 1
                            else:
                                lean_dir = -1

                            lean = r_r - r_l

                            bottom_r_l: int = r_l + side_len
                            bottom_c_l: int = c_l + (lean_dir * lean)
                            bottom_r_r: int = r_r + side_len
                            bottom_c_r: int = c_r + (lean_dir * lean)

                            if bottom_r_l < row_num and bottom_c_l < col_num and bottom_c_l >= 0 and field[bottom_r_l][bottom_c_l]:
                                if bottom_r_r < row_num and bottom_c_r < col_num and bottom_c_r >= 0 and field[bottom_r_r][bottom_c_r]:
                                    squares_num += 1

    return squares_num

def main():
    print(solve_03_2("input.txt"))

if __name__ == '__main__':
    main()
