from typing import List, Tuple, Dict, Set
import numpy as np
from collections import deque
import heapq
from math import sqrt
import copy


def print_grid(grid):
    width = max(len(str(x)) for row in grid for x in row)

    for row in grid:
        print(" ".join(f"{x:>{width}}" for x in row))


def distance_map(
    grid: np.ndarray, goals: List[Tuple[int, int]]
) -> Dict[Tuple[int, int], int]:
    """
    Multi-source BFS from all goal cells.
    grid: 0 = walkable, 1 = wall (must be the ORIGINAL grid, before scores overwrite it)
    Returns {(row, col): shortest distance to the nearest goal}
    """
    dist = {g: 0 for g in goals}
    q = deque(goals)
    rows, cols = grid.shape
    while q:
        r, c = q.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and grid[nr, nc] == 0
                and (nr, nc) not in dist
            ):
                dist[(nr, nc)] = dist[(r, c)] + 1
                q.append((nr, nc))
    return dist


starts = []
ends = []

grid = []

segments = []


with open("Day10.txt") as f:
    row_i = 0
    for line in f:
        if line == "\n":
            segments.append({"grid": np.array(grid), "starts": starts, "ends": ends})
            grid = []
            starts = []
            ends = []
            row_i = 0
            continue
        row = []
        col_i = 0
        line = line.strip("\n")
        for char in line:
            if char == "#":
                row.append(1)
            elif char == "S":
                row.append(0)
                ends.append((row_i, col_i))
            elif char == "@":
                row.append(0)
                starts.append((row_i, col_i))
            else:
                row.append(0)
            col_i += 1
        grid.append(row)
        row_i += 1
segments.append({"grid": np.array(grid), "starts": starts, "ends": ends})


for segment in segments:
    # Keep an untouched copy of the walls, since "grid" gets overwritten with scores below
    segment["walls"] = segment["grid"].copy()

    grid_score = distance_map(segment["walls"], segment["ends"])

    for (row, col), score in grid_score.items():
        segment["grid"][row][col] = score

    segment["score"] = grid_score
    print_grid(segment["grid"])
    print("\n")



def get_score(grid_score, robotPositions):
    score = 0
    for pos in robotPositions:
        score += grid_score[pos]
    return score

def update_positions(positions, move):
    for i in range(len(positions)):
        row, col = positions[i]
        directions = [
            (row + 1, col),
            (row - 1, col),  # Down, Up
            (row, col + 1),
            (row, col - 1),  # Right, Left
        ]
        if directions[move] in grid_score:
            positions[i] = directions[move]
    
def check_move(grid_score, move, robotPos, current_depth, depth=6):
    score = get_score(grid_score, robotPos)
    if current_depth == depth or score == 0:
        return score
    
    robotPositions = copy.deepcopy(robotPos)
    

    update_positions(robotPositions, move)
    best_score = 1000000000000000000000
    for i in range(4):
        if move == 0 and i==1:
            continue
        if move == 1 and i==0:
            continue
        if move == 2 and i==3:
            continue
        if move == 3 and i==2:
            continue
        score = check_move(grid_score, i, robotPositions, current_depth+1)
        if score < best_score:
            best_score = score
    return best_score

DIRS = {"D": (1, 0), "U": (-1, 0), "R": (0, 1), "L": (0, -1)}

def step(walls, positions, dr, dc):
    rows, cols = walls.shape
    new = set()
    for r, c in positions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and walls[nr, nc] == 0:
            new.add((nr, nc))
        else:
            new.add((r, c))      # blocked: robot stays put
    return frozenset(new)       

import heapq, itertools

def solve_weighted(segment, W=3.0, max_states=2_000_000):
    walls = segment["walls"]
    goals = set(segment["ends"])
    start = frozenset(segment["starts"])
    dist = segment["score"]                       # distance to nearest S, from distance_map

    def h(state):
        return max(dist[p] for p in state)        # admissible: one move cuts any distance by at most 1

    counter = itertools.count()                   # tie-breaker so heapq never compares frozensets
    best_g = {start: 0}
    parent = {start: None}
    pq = [(W * h(start), next(counter), 0, start)]

    while pq:
        f, _, g, state = heapq.heappop(pq)
        if g > best_g.get(state, float("inf")):
            continue                              # stale queue entry
        if state <= goals:
            moves = []
            while parent[state] is not None:
                state, m = parent[state]
                moves.append(m)
            return "".join(reversed(moves))
        if len(best_g) > max_states:
            print("giving up: state cap hit")
            return None
        for m, (dr, dc) in DIRS.items():
            nxt = step(walls, state, dr, dc)
            ng = g + 1
            if ng < best_g.get(nxt, float("inf")):
                best_g[nxt] = ng
                parent[nxt] = (state, m)
                heapq.heappush(pq, (ng + W * h(nxt), next(counter), ng, nxt))
    return None

message_length = 1
for segment in segments:
    # for W in (3, 2, 1.5, 1.2, 1):
    solution = solve_weighted(segment, W=1)
        # print(W, len(ans) if ans else None, ans)
    # solution = solve_weighted(segment)
    print(len(solution))
    message_length *= len(solution)
print(message_length)


