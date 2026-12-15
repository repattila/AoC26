import sys

def main():
    connections: dict[int, set[int]] = dict()

    with open("res/input.txt", "r", encoding="utf-8") as file:
        for line in file:
            match line.split("-"):
                case [s, es]:
                    start = int(s)
                    for e in es.split(","):
                        end = int(e)

                        if connections.get(start) == None:
                            connections[start] = set()

                        connections[start].add(end)

                        if connections.get(end) == None:
                            connections[end] = set()

                        connections[end].add(start)
                case _:
                    print(f"Unexpected line: {line}")
                    sys.exit(1)

    corners: set[int] = set()
    sides: set[int] = set()
    all_nodes: set[int] = set()

    for connection in connections.items():
        all_nodes.add(connection[0])
        if len(connection[1]) == 2:
            corners.add(connection[0])
        elif len(connection[1]) == 3:
            sides.add(connection[0])

    print(connections)
    print(corners)
    print(sides)

    field: list[list[int]] = list()
    row_count: int = 0
    while populate_row(row_count, field, connections, corners, sides, all_nodes):
        row_count += 1

    for row in field:
        print(row)

    middle_node_ind = (row_count - 1) // 2
    print(f"The middle node: {field[middle_node_ind][middle_node_ind]}")

    baseline = [(47, 30), (29, 59), (56, 35)]
    reference_points: list[tuple[int, int]] = [(0, 0), (0, 0), (0, 0)]
    res_point: tuple[int, int]
    i: int = 0
    j: int = 0
    for row in field:
        j = 0
        for elem in row:
            if elem == 1:
                reference_points[0] = (i, j)
            elif elem == 2:
                reference_points[1] = (i, j)
            elif elem == 3:
                reference_points[2] = (i, j)
            elif elem == 2026:
                res_point = (i, j)

            j += 1
        
        i += 1

    rotate_count = 0
    flip_count = 0
    mapped_ref_points = reference_points
    mapped_res_point = res_point
    while flip_count < 4 and not check_reference_points(mapped_ref_points, baseline):
        print(mapped_ref_points)

        if rotate_count < 4:
            mapped_ref_points = list(map(lambda p: rotate(p, (middle_node_ind, middle_node_ind)), mapped_ref_points))
            mapped_res_point = rotate(mapped_res_point, (middle_node_ind, middle_node_ind))
            rotate_count += 1
        elif flip_count == 0:
            mapped_ref_points = list(map(lambda p: flip_horizontal(p, row_count), reference_points))
            mapped_res_point = flip_horizontal(res_point, row_count)
            flip_count += 1
            rotate_count = 0
        elif flip_count == 1:
            mapped_ref_points = list(map(lambda p: flip_diagonal(p, row_count), reference_points))
            mapped_res_point = flip_diagonal(res_point, row_count)
            flip_count += 1
            rotate_count = 0
        else:
            mapped_ref_points = list(map(lambda p: flip_vertical(p, row_count), reference_points))
            mapped_res_point = flip_vertical(res_point, row_count)
            flip_count += 1
            rotate_count = 0

    ref_diff_r = baseline[0][0] - mapped_ref_points[0][0]
    ref_diff_c = baseline[0][1] - mapped_ref_points[0][1]
    print(mapped_res_point[0] + ref_diff_r, mapped_res_point[1] + ref_diff_c)

def check_reference_points(ref_points, baseline) -> bool:
    ref_diff_r = baseline[0][0] - ref_points[0][0]
    ref_diff_c = baseline[0][1] - ref_points[0][1]
    return ( ref_diff_r == (baseline[1][0] - ref_points[1][0]) and 
        ref_diff_r == (baseline[2][0] - ref_points[2][0]) and
        ref_diff_c == (baseline[1][1] - ref_points[1][1]) and
        ref_diff_c == (baseline[2][1] - ref_points[2][1])
    )

def flip_horizontal(point: tuple[int, int], field_len: int) -> tuple[int, int]:
    return (field_len - 1 - point[0], point[1])

def flip_vertical(point: tuple[int, int], field_width: int) -> tuple[int, int]:
    return (point[0], field_width - 1 - point[1])

def flip_diagonal(point: tuple[int, int], field_len: int) -> tuple[int, int]:
    return (field_len - 1 - point[1], field_len - 1 - point[0])

def rotate(point: tuple[int, int], center: tuple[int, int]) -> tuple[int, int]:
    d = (point[0] - center[0], point[1] - center[1])
    return (-1 * d[1] + center[0], d[0] + center[1])

def populate_row(row_count, field: list[list[int]], connections: dict[int, set[int]], corners: set[int], sides: set[int], free_nodes: set[int]) -> bool:
    print(row_count)
    
    row: list[int] = list()
    if row_count == 0:
        curr_node = corners.pop()
        row.append(curr_node)
        free_nodes.remove(curr_node)

        while True:
            next_nodes = connections.get(curr_node)
            if next_nodes != None:
                for next_node in next_nodes:
                    if next_node in sides and next_node in free_nodes:
                        row.append(next_node)
                        free_nodes.remove(next_node)
                        curr_node = next_node
                        break
                    elif next_node in corners and next_node in free_nodes:
                        row.append(next_node)
                        free_nodes.remove(next_node)
                        field.append(row)
                        return True
                else:
                    return False
            else:
                return False
    else:
        for prev_row_node in field[row_count-1]:
            next_nodes = connections.get(prev_row_node)
            if next_nodes != None:
                for next_node in next_nodes:
                    if next_node in free_nodes:
                        row.append(next_node)
                        free_nodes.remove(next_node)
                        break
                else:
                    return False
            else:
                return False

        field.append(row)
        return True

if __name__ == "__main__":
    main()
