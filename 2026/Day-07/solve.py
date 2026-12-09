import time
import numpy as np
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import spsolve
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr

def resolve(item, items, resolved, prev_item=None):
    if item in resolved:
        return resolved[item]
    definition = [i[1] for i in items if i[0] == item][0]
    if "at" in definition:
        pos = tuple(map(int,definition[3:].split(",")))
        resolved[item] = pos
    elif "from" in definition:
        diff, ref = definition.split(" from ")
        dx,dy = tuple(map(int,diff.split(",")))
        ref_pos = resolve(ref, items, resolved)
        pos = (ref_pos[0] + dx, ref_pos[1] + dy)
        resolved[item] = pos
    else:
        definition = definition.strip("between ")
        a,b = definition.split(" and ")
        posa = resolve(a, items, resolved, prev_item=item)
        posb = resolve(b, items, resolved, prev_item=item)
        pos = ((posa[0] + posb[0])//2,(posa[1] + posb[1])//2)
        resolved[item] = pos
    return pos

def part1(items):
    resolved = {}
    pos = resolve("SHOVEL", items, resolved)
    return f"{pos[0]},{pos[1]}"

def part2(items):
    x_eqs = []
    y_eqs = []
    for item in items:
        left, right = item
        if "at" in right:
            pos = tuple(map(int,right[3:].split(",")))
            x_eqs.append(sp.Eq(parse_expr(f"{left}_x"),pos[0]))
            y_eqs.append(sp.Eq(parse_expr(f"{left}_y"),pos[1]))
        elif "from" in right:
            diff, ref = right.split(" from ")
            dx,dy = tuple(map(int,diff.split(",")))
            x_eqs.append(sp.Eq(parse_expr(f"{left}_x"),parse_expr(f"{ref}_x + {dx}")))
            y_eqs.append(sp.Eq(parse_expr(f"{left}_y"),parse_expr(f"{ref}_y + {dy}")))
        else:
            right = right.strip("between ")
            a,b = right.split(" and ")
            x_eqs.append(sp.Eq(parse_expr(f"2*{left}_x"),parse_expr(f"{a}_x + {b}_x")))
            y_eqs.append(sp.Eq(parse_expr(f"2*{left}_y"),parse_expr(f"{a}_y + {b}_y")))
    x_vars = list(set().union(*(eq.free_symbols for eq in x_eqs)))
    y_vars = list(set().union(*(eq.free_symbols for eq in y_eqs)))
    x_solution = next(iter(sp.linsolve(x_eqs, x_vars)))
    y_solution = next(iter(sp.linsolve(y_eqs, y_vars)))
    x = x_solution[x_vars.index(sp.Symbol("X_x"))]
    y = y_solution[y_vars.index(sp.Symbol("X_y"))]
    return f"{x},{y}"

with open("input.txt") as file:
    data = file.read().split("\n")
items = [tuple(line.split(" is ")) for line in data]

start = time.perf_counter()
res1 = part1(items)
print(f"Part 1: {res1} -- {time.perf_counter()-start:.4f} s")
start = time.perf_counter()
res2 = part2(items)
print(f"Part 2: {res2} -- {time.perf_counter()-start:.4f} s")