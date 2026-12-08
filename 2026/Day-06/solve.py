import time

def part1(connections):
    corners = [(c, connections[c]) for c in connections if len(connections[c]) == 2 ]
    placed = set()
    x,y = (0,0)
    #place the "top" row
    curr = corners[0]
    positions = {(0,0):curr}
    placed.add(curr[0])
    while len(connections) != len(placed):
        x = 0
        while True:
            curr = positions[(x,y)]
            connected = sorted([(l, connections[l]) for l in curr[1] if l not in placed], key=lambda n: len(n[1]))
            if y == 0: #we're in the top row; there should only be two options
                if len(connected) == 1: #right_side corner
                    positions[(x, y+1)] = connected[0]
                    placed.add(connected[0][0])
                    width = x
                    break
                positions[(x+1,y)] = connected[0]
                placed.add(connected[0][0])
                positions[(x,y+1)] = connected[1]
                placed.add(connected[1][0])
            else: #somewhere in the middle (there is only a node below)
                positions[(x, y+1)] = connected[0]
                placed.add(connected[0][0])
                if x == width: #this is the last light in the row
                    break
            x += 1
        y += 1

    return positions[(width//2,y//2)][0], positions

        


def part2(positions):
    reference_points = sorted([(positions[p][0], p) for p in positions if positions[p][0] in [1,2,3]],key=lambda x: x[0])
    new_frame_points = [
        (1,(47,30)),
        (2,(29,59)),
        (3,(56,35)),
        ]
    midx = max(p[0] for p in positions)//2
    midy = max(p[1] for p in positions)//2
    #perform rotations until the orientation seems to be correct?
    rotations = 0
    while abs(reference_points[0][1][0] - new_frame_points[0][1][0]) != abs(reference_points[1][1][0] - new_frame_points[1][1][0]):
        for i,point in enumerate(reference_points):
            pos = point[1]
            rot_pos = (midx - midy + pos[1], midx+midy - pos[0])
            reference_points[i] = (point[0], rot_pos)
        rotations += 1
    tx = new_frame_points[0][1][0] - reference_points[0][1][0]
    ty = new_frame_points[0][1][1] - reference_points[0][1][1]
    pos = [p for p in positions if positions[p][0] == 2026][0]
    for i in range(rotations):
        pos = (midx - midy + pos[1], midx + midy - pos[0])
    return f"{pos[0]+tx},{pos[1]+ty}"


with open("input.txt") as file:
    data = file.read().split("\n")

connections = {}
for line in data:
    node, connected = line.split("-")
    connected = list(map(int, connected.split(",")))
    node = int(node)
    for c in connected:
        connections[node] = connections.setdefault(node, []) + [c]
        connections[c] = connections.setdefault(c, []) + [node]

start = time.perf_counter()
res1, positions = part1(connections)
print(f"Part 1: {res1} -- {time.perf_counter()-start:.4f} s")
start = time.perf_counter()
res2 = part2(positions)
print(f"Part 2: {res2} -- {time.perf_counter()-start:.4f} s")