import sys
from abc import ABC

class Location(ABC):
    ...

class At(Location):
    pos: tuple[int, int]

class From(Location):
    pos: tuple[int, int]
    from_loc: str

class Between(Location):
    b_loc_1: str
    b_loc_2: str

def read_input(file_name: str) -> dict[str, Location]:
    locations: dict[str, Location] = dict()

    with open(f"res/{file_name }", "r", encoding="utf-8") as file:
        for line in file:
            if "at" in line:
                match line.strip().split(" "):
                    case [n, _, _, pos]:
                        match pos.split(","):
                            case [x, y]:
                                loc = At()
                                loc.pos = (int(x), int(y))
                                locations[n] = loc
                            case _:
                                print(f"Unexpected position string: {pos}")
                                sys.exit(1)
                    case _:
                        print(f"Unexpected line: {line}")
                        sys.exit(1)
            elif "from" in line:
                match line.strip().split(" "):
                    case [n, _, pos, _, f]:
                        match pos.split(","):
                            case [x, y]:
                                loc = From()
                                loc.pos = (int(x), int(y))
                                loc.from_loc = f
                                locations[n] = loc
                            case _:
                                print(f"Unexpected position string: {pos}")
                                sys.exit(1)
                    case _:
                        print(f"Unexpected line: {line}")
                        sys.exit(1)
            elif "between" in line:
                match line.strip().split(" "):
                    case [n, _, _, b1, _, b2]:
                        loc = Between()
                        loc.b_loc_1 = b1
                        loc.b_loc_2 = b2
                        locations[n] = loc
                    case _:
                        print(f"Unexpected line: {line}")
                        sys.exit(1)

    return locations

def extend_locations(locations: dict[str, Location]) -> dict[str, Location]:
    result: dict[str, Location] = dict()
    for (name, loc) in locations.items():
        result[name] = loc

        if isinstance(loc, From):
            reverse_loc = From()
            reverse_loc.from_loc = name
            reverse_loc.pos = (loc.pos[0] * -1, loc.pos[1] * -1)

            result[loc.from_loc] = reverse_loc

    return result


def get_pos(locations: dict[str, Location], name: str) -> tuple[int, int]:
    loc = locations.get(name)
    if loc != None:
        if isinstance(loc, At):
            return loc.pos
        elif isinstance(loc, From):
            from_loc = get_pos(locations, loc.from_loc)
            return (from_loc[0] + loc.pos[0], from_loc[1] + loc.pos[1])
        elif isinstance(loc, Between):
            b1_loc = get_pos(locations, loc.b_loc_1)
            b2_loc = get_pos(locations, loc.b_loc_2)
            return ((b1_loc[0] + b2_loc[0]) // 2, (b1_loc[1] + b2_loc[1]) // 2)
        else:
            print(f"Unexpected location: {loc}")
            sys.exit(1)
    else:
        print(f"Unexpected location name: {name}!")
        sys.exit(1)

def main():
    locations = read_input("input.txt")
    locations = extend_locations(locations)

    for k in locations.keys():
        print(f"{k}", end=',')

    print(get_pos(locations, "X"))

if __name__ == "__main__":
    main()
