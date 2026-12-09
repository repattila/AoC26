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
    row_num: int = 0
    while populate_row(row_num, field, connections, corners, sides, all_nodes):
        row_num += 1

    print(field)

    middle_node_ind = (row_num - 1) // 2
    print(f"The middle node: {field[middle_node_ind][middle_node_ind]}")

def populate_row(row_num, field: list[list[int]], connections: dict[int, set[int]], corners: set[int], sides: set[int], free_nodes: set[int]) -> bool:
    print(row_num)
    
    row: list[int] = list()
    if row_num == 0:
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
        for prev_row_node in field[row_num-1]:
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
