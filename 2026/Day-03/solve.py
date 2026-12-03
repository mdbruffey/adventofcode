import time

def part1(data):
    #place tree locations in an index for x and y positions
    y_index, x_index = {}, {}
    for i in range(len(data)):
        for j in range(len(data[0])):
            if data[i][j] == "#":
                tree = (i, j)
                if i in y_index:
                    y_index[i].append(tree)
                else:
                    y_index[i] = [tree]
                if j in x_index:
                    x_index[j].append(tree)
                else:
                    x_index[j] = [tree]

    #sort the indexed lists by position on the cross axis
    for i in y_index:
        y_index[i] =  sorted(y_index[i], key=lambda t: t[1])
    for j in x_index:
        x_index[j] =  sorted(x_index[j], key=lambda t: t[0])

    #find squares
    count = 0
    for row in range(len(data)):
        if row not in y_index:
            continue
        trees = y_index[row]
        for p1 in trees:
            y1, x1 = p1
            for p2 in [t for t in y_index[y1] if t[1] > x1]:
                y2, x2 = p2
                s = x2-x1
                for p3 in [t for t in x_index[x2] if t[0] - y2 == s]:
                    y3, _ = p3
                    if (y3, x1) in y_index[y3]:
                        count += 1
    return count


def part2(data):
    trees = []
    for i in range(len(data)):
        for j in range(len(data[0])):
            if data[i][j] == "#":
                trees.append((i, j))
    unseen_trees = set(trees)
    count = 0
    for tree in trees:
        y1, x1 = tree
        for p2 in unseen_trees:
            y2, x2 = p2
            if y2 < y1 or x2 <= x1:
                continue
            dx = x2-x1
            dy = y2-y1
            if (y2 + dx, x2 - dy) in unseen_trees and (y1 + dx, x1 - dy) in unseen_trees:
                count += 1
        unseen_trees.remove(tree)
    return count

with open("input.txt") as file:
    data = file.read().split("\n")



start = time.perf_counter()
res1 = part1(data)
print(f"Part 1: {res1} -- {time.perf_counter()-start:.4f} s")
start = time.perf_counter()
res2 = part2(data)
print(f"Part 2: {res2} -- {time.perf_counter()-start:.4f} s")