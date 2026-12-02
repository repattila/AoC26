ids: dict[int, int] = {}

with open("res/input.txt", "r", encoding="utf-8") as file:
    for line in file:
        curr_id = int(line)
        if ids.get(curr_id) == None:
            ids[curr_id] = 1
        else:
            ids[curr_id] += 1

ids_sorted = list(ids.items())
ids_sorted.sort(reverse=True, key=lambda i: i[1])

print(ids_sorted)

print(f"{ids_sorted[0][0] * ids_sorted[1][0] * ids_sorted[2][0]}")
print(f"{ids_sorted[-1][0] * ids_sorted[-2][0] * ids_sorted[-3][0]}")
