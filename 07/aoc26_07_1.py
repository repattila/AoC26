import sys

class Location:
    pos: tuple[int, int] | None
    from_loc: str | None
    b_loc_1: str | None
    b_loc_2: str | None

    def __init__(self) -> None:
        self.pos = None
        self.from_loc = None
        self.b_loc_1 = None
        self.b_loc_2 = None

def read_input(file_name: str) -> dict[str, Location]:
    locations: dict[str, Location] = dict()

    with open(f"res/{file_name }", "r", encoding="utf-8") as file:
        for line in file:
            if "at" in line:
                match line.strip().split(" "):
                    case [n, _, _, pos]:
                        match pos.split(","):
                            case [x, y]:
                                loc = Location()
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
                                loc = Location()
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
                        loc = Location()
                        loc.b_loc_1 = b1
                        loc.b_loc_2 = b2
                        locations[n] = loc
                    case _:
                        print(f"Unexpected line: {line}")
                        sys.exit(1)

    return locations

def get_pos(locations: dict[str, Location], name: str) -> tuple[int, int]:
    loc = locations.get(name)
    if loc != None:
        if loc.pos != None and loc.from_loc == None and loc.b_loc_1 == None and loc.b_loc_2 == None:
            return loc.pos
        elif loc.pos != None and loc.from_loc != None and loc.b_loc_1 == None and loc.b_loc_2 == None:
            from_loc = get_pos(locations, loc.from_loc)
            return (from_loc[0] + loc.pos[0], from_loc[1] + loc.pos[1])
        elif loc.pos == None and loc.from_loc == None and loc.b_loc_1 != None and loc.b_loc_2 != None:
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
    print(get_pos(locations, "SHOVEL"))

if __name__ == "__main__":
    main()
