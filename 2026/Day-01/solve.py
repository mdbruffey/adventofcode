import time

def part1(data):
    freqs = {}
    for id in data:
        freqs[id] = freqs.setdefault(id,0) + 1
    items = freqs.items()
    top = [x[0] for x in sorted(items, key=lambda x: x[1])[-3:]]

    return top[0]*top[1]*top[2]

def part2(data):
    freqs = {}
    for id in data:
        freqs[id] = freqs.setdefault(id,0) + 1
    items = freqs.items()
    bot = [x[0] for x in sorted(items, key=lambda x: x[1])[:3]]
    return bot[0]*bot[1]*bot[2]

with open("input.txt") as file:
    data = list(map(int,(file.read().split("\n"))))

start = time.perf_counter()
res1 = part1(data)
print(f"Part 1: {res1} -- {time.perf_counter()-start:.4f} s")
start = time.perf_counter()
res2 = part2(data)
print(f"Part 2: {res2} -- {time.perf_counter()-start:.4f} s")