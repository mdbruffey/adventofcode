import time
import itertools

def process(instructions):
    value = "0"
    for instruction in instructions:
        if "bksp" in instruction:
            if len(value) == 1:
                new_value = "0"
            else:
                new_value = value[:-1]
        elif "oct" in instruction:
            new_value = f"{int(value):o}"
        elif "*" in instruction:
            new_value = str(int(value)*int(instruction[-1]))
        elif "/" in instruction:
            new_value = str(int(value)//int(instruction[-1]))
        elif "->" in instruction:
            new_value = value.replace(instruction[0],instruction[-1])
        else:
            new_value = value + instruction
        if len(new_value) <= 4:
            value = new_value
    return int(value)

def part1(data):
    results = []
    for i in range(1,4):
        for combo in itertools.product(data,repeat=i):
            result = process(combo)
            if result:
                results.append((result,combo))

    results = sorted(results, key=lambda x: x[0])
    #for result in results:
        #print(f"{result[0]}: {result[1]}")
    return sum(set([x[0] for x in results]))

def part2(data):
    values = set()
    queue = [tuple([x for x in data if len(x) == 1])]
    seen = set()
    while len(queue):
        curr = queue.pop(0)
        value = process(curr)
        if not value:
            continue
        if value not in values:
            values.add(value)
        for inst in data:
            next = (inst, value)
            if next not in seen:
                queue.append(curr + (inst,))
                seen.add(next)
    return sum(values)




with open("input.txt") as file:
    data = [x.strip("[]") for x in file.read().split("] [")]

start = time.perf_counter()
res1 = part1(data)
print(f"Part 1: {res1} -- {time.perf_counter()-start:.4f} s")
start = time.perf_counter()
res2 = part2(data)
print(f"Part 2: {res2} -- {time.perf_counter()-start:.4f} s")