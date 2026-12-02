import time

path = "roygbv"

def part1(data):
    i = 0
    for inst in data:
        next = path.find(inst)
        if i%len(path) >= next:
            i += next + len(path)- i%len(path)
        else:
            i += next - i%len(path)
    return i

def part2(data):
    data = list(data)
    priority = "rvbgyo"
    freqs = {}
    for wp in priority:
        freqs[wp] = data.count(wp)
    distance = 0
    items = [item for item in freqs.items() if item[1] != 0]
    for i, item in enumerate(items):
        wp, count = item
        index = priority.find(wp)
        if index:
            distance += len(path) - priority.find(wp) + priority.find(items[i-1][0])
            distance += len(path)*(count-1)
        else:
            distance += len(path)*count
    return distance


with open("input.txt") as file:
    data = file.read()

start = time.perf_counter()
res1 = part1(data)
print(f"Part 1: {res1} -- {time.perf_counter()-start:.4f} s")
start = time.perf_counter()
res2 = part2(data)
print(f"Part 2: {res2} -- {time.perf_counter()-start:.4f} s")