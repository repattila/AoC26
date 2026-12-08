import sys

connections: dict[int, set[int]] = dict()

with open("res/example1.txt", "r", encoding="utf-8") as file:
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



print(connections)

