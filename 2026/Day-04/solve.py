import time

def all_match(slices):
    for i in range(len(slices[0])):
        group = [x[i] for x in slices[:-1] if x[i] != "?"]
        last = slices[-1]
        if i < len(last) and last[i] != "?":
            group += last[i]
        if len(set(group)) > 1:
            return False
    return True

def part1(data):
    count = 0
    for code in data:
        for i in range(2,len(code)):
            slices = [code[j:j+i] for j in range(0,len(code)-i,i)] + [code[-(len(code)%i):]]
            if all_match(slices):
                count += i
                break
    return count

def part2(data):
    code = "".join(data)
    for i in range(2,len(code)):
        slices = [code[j:j+i] for j in range(0,len(code)-i,i)] + [code[-(len(code)%i):]]
        if all_match(slices):
            return i
    return 

with open("input.txt") as file:
    data = file.read().split("\n")

start = time.perf_counter()
res1 = part1(data)
print(f"Part 1: {res1} -- {time.perf_counter()-start:.4f} s")
start = time.perf_counter()
res2 = part2(data)
print(f"Part 2: {res2} -- {time.perf_counter()-start:.4f} s")