import copy

import cProfile
import pstats


grid = []
with open("Day9.txt") as f:
    for line in f:
        line = line.strip("\n")
        row = []
        for char in line:
            row.append(char)
        grid.append(row)

char_to_time = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0, ".": 0}

char_order = ".#|-F7LJ"
top_connections = {2, 4, 5}
right_connections = {3, 7, 5}
bottom_connections = {2, 7, 6}
left_connections = {3, 6, 4}

logic_cases = {
    # Corners
    "1001": "F",
    "1100": "7",
    "0110": "J",
    "0011": "L",
    "0101": "|",
    "1010": "-",
    # One Empty Square
}


def get_time(grid):
    total_time = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            position_factor = j * 1000 + i + 1
            total_time += char_to_time[grid[i][j]] * position_factor
    return total_time


CHAR_TO_INDEX = {
    char: i for i, char in enumerate(char_order)
}
def get_neighbor_value(grid, i, j):
    if not (0 <= i < len(grid) and 0 <= j < len(grid[0])):
        return 1
    return CHAR_TO_INDEX[grid[i][j]]

rows_len = len(grid)
cols_len = len(grid[0])
def valid_index(row, col):
    return 0 <= row < rows_len and 0 <= col < cols_len

def print_grid(grid):
    for row in grid:
        print("".join(row))                
        


from collections import deque

def fill_avaible(grid):
    rows, cols = len(grid), len(grid[0])

    pipe_checks = [
        ("-", 3, left_connections, 1, right_connections),
        ("|", 0, top_connections, 2, bottom_connections),
        ("F", 1, right_connections, 2, bottom_connections),
        ("7", 3, left_connections, 2, bottom_connections),
        ("J", 0, top_connections, 3, left_connections),
        ("L", 0, top_connections, 1, right_connections),
    ]

    wall_checks = [
        ({CHAR_TO_INDEX[c] for c in ("-", "L", "J")}, top_connections),
        ({CHAR_TO_INDEX[c] for c in ("|", "L", "F")}, right_connections),
        ({CHAR_TO_INDEX[c] for c in ("-", "F", "7")}, bottom_connections),
        ({CHAR_TO_INDEX[c] for c in ("|", "7", "J")}, left_connections)
    ]

    directions = [
        (-1, 0), (0, 1), (1, 0), (0, -1)
    ]

    queue = deque()
    queued = set()

    def enqueue(r, c):
        if (0 <= r < rows and 0 <= c < cols
                and grid[r][c] == "."
                and (r, c) not in queued):
            queue.append((r, c))
            queued.add((r, c))

    # Initially enqueue all unknown cells
    for r in range(rows):
        for c in range(cols):
            enqueue(r, c)

    while queue:
        row, col = queue.popleft()
        queued.remove((row, col))

        if grid[row][col] != ".":
            continue

        top = get_neighbor_value(grid, row - 1, col)
        right = get_neighbor_value(grid, row, col + 1)
        bottom = get_neighbor_value(grid, row + 1, col)
        left = get_neighbor_value(grid, row, col - 1)

        values = [top, right, bottom, left]

        connection_sets = [
            top_connections,
            right_connections,
            bottom_connections,
            left_connections
        ]

        connections = sum(
            value in connection_set
            for value, connection_set in zip(values, connection_sets)
        )

        if connections > 2:
            return False

        if (
            connections < 2
            and 0 not in values
            and 0 <= row - 1 < rows
            and 0 <= col - 1 < cols
            and 0 <= row + 1 < rows
            and 0 <= col + 1 < cols
        ):
            return False

        # Check whether the pipe is directly determined
        determined = None

        for pipe, idx_a, set_a, idx_b, set_b in pipe_checks:
            if values[idx_a] in set_a and values[idx_b] in set_b:
                determined = pipe
                break

        if determined is None:
            # Normalize walls and connections
            for i, (walls, connection_set) in enumerate(wall_checks):
                if values[i] in walls:
                    values[i] = 1

                if values[i] in connection_set:
                    values[i] = 0

            logic_value = "".join(map(str, values))
            determined = logic_cases.get(logic_value)

        if determined is not None:
            grid[row][col] = determined

            # Only neighbors can be affected by this change
            for dr, dc in directions:
                enqueue(row + dr, col + dc)

    return grid

grid = fill_avaible(grid)





print_grid(grid)
print(get_time(grid))

def get_best_pos(grid):
    visited = set()
    total_circuits = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] != "#":
                total_circuits += 1

    current = (0, 0)
    while True:
        visited.add(current)
        candidates = []
        if grid[current[0]][current[1]] == '.':
            return current
        if grid[current[0]][current[1]] == "|":
            if valid_index(current[0] + 1, current[1]):
                candidates.append((current[0] + 1, current[1]))
            if valid_index(current[0] - 1, current[1]):
                candidates.append((current[0] - 1, current[1]))

        elif grid[current[0]][current[1]] == "-":
            if valid_index(current[0], current[1] + 1):
                candidates.append((current[0], current[1] + 1))
            if valid_index(current[0], current[1] - 1):
                candidates.append((current[0], current[1] - 1))

        elif grid[current[0]][current[1]] == "F":
            if valid_index(current[0], current[1] + 1):
                candidates.append((current[0], current[1] + 1))
            if valid_index(current[0] + 1, current[1]):
                candidates.append((current[0] + 1, current[1]))

        elif grid[current[0]][current[1]] == "7":
            if valid_index(current[0], current[1] - 1):
                candidates.append((current[0], current[1] - 1))
            if valid_index(current[0] + 1, current[1]):
                candidates.append((current[0] + 1, current[1]))

        elif grid[current[0]][current[1]] == "L":
            if valid_index(current[0], current[1] + 1):
                candidates.append((current[0], current[1] + 1))
            if valid_index(current[0] - 1, current[1]):
                candidates.append((current[0] - 1, current[1]))

        elif grid[current[0]][current[1]] == "J":
            if valid_index(current[0], current[1] - 1):
                candidates.append((current[0], current[1] - 1))
            if valid_index(current[0] - 1, current[1]):
                candidates.append((current[0] - 1, current[1]))

        found_cand = False
        for candiate in candidates:
            if candiate in visited:
                continue
            found_cand = True
            current = candiate

        if not found_cand:
            break
    if len(visited) == total_circuits:
        return (-2, -2)
    return (-1, -1)


def is_one_loop(grid):
    visited = set()
    total_circuits = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] != "#":
                total_circuits += 1

    current = (0, 0)
    while True:
        visited.add(current)
        candidates = []
        if grid[current[0]][current[1]] == "|":
            if valid_index(current[0] + 1, current[1]):
                candidates.append((current[0] + 1, current[1]))
            if valid_index(current[0] - 1, current[1]):
                candidates.append((current[0] - 1, current[1]))

        elif grid[current[0]][current[1]] == "-":
            if valid_index(current[0], current[1] + 1):
                candidates.append((current[0], current[1] + 1))
            if valid_index(current[0], current[1] - 1):
                candidates.append((current[0], current[1] - 1))

        elif grid[current[0]][current[1]] == "F":
            if valid_index(current[0], current[1] + 1):
                candidates.append((current[0], current[1] + 1))
            if valid_index(current[0] + 1, current[1]):
                candidates.append((current[0] + 1, current[1]))

        elif grid[current[0]][current[1]] == "7":
            if valid_index(current[0], current[1] - 1):
                candidates.append((current[0], current[1] - 1))
            if valid_index(current[0] + 1, current[1]):
                candidates.append((current[0] + 1, current[1]))

        elif grid[current[0]][current[1]] == "L":
            if valid_index(current[0], current[1] + 1):
                candidates.append((current[0], current[1] + 1))
            if valid_index(current[0] - 1, current[1]):
                candidates.append((current[0] - 1, current[1]))

        elif grid[current[0]][current[1]] == "J":
            if valid_index(current[0], current[1] - 1):
                candidates.append((current[0], current[1] - 1))
            if valid_index(current[0] - 1, current[1]):
                candidates.append((current[0] - 1, current[1]))

        found_cand = False
        for candiate in candidates:
            if candiate in visited:
                continue
            found_cand = True
            current = candiate

        if not found_cand:
            break
    return len(visited) == total_circuits


count = 0

def is_valid_grid(grid):
    global char_order, count

    new_grid = [row[:] for row in grid]
    row, col = get_best_pos(new_grid)
    if row == -2:
        return {"valid": True, "grid": new_grid}
    if row == -1: 
        return {"valid": False, "grid": []}
    top = get_neighbor_value(grid, row - 1, col)
    right = get_neighbor_value(grid, row, col + 1)
    bottom = get_neighbor_value(grid, row + 1, col)
    left = get_neighbor_value(grid, row, col - 1)
    
    chars_index = set()
    end_points = 0
    if top in top_connections:
        end_points += 1
        chars_index = bottom_connections

    if bottom in bottom_connections:
        end_points += 1
        chars_index = top_connections

    if left in left_connections:
        end_points += 1
        chars_index = right_connections

    if right in right_connections:
        end_points += 1
        chars_index = left_connections

    if len(chars_index) == 0 or end_points > 2:
        return {"valid": False, "grid": []}
    if end_points < 2 and valid_index(row-1, col-1) and valid_index(row+1, col+1):
        if not (top == 0 or right == 0 or left == 0 or bottom == 0):
            return {"valid": False, "grid": []}
    
    for i in chars_index:

        new_grid[row][col] = char_order[i]
        filled_grid = fill_avaible([row[:] for row in new_grid])

        if not filled_grid:
            continue
        check = is_valid_grid(filled_grid)
        if check["valid"]:
            return check
    # print("-----------------")
    # print_grid(grid)
    # print("-----------------")
    count+=1
    print(count)
    if is_one_loop(new_grid):
        return {"valid": True, "grid": new_grid}
    return {"valid": False, "grid": []}


profiler = cProfile.Profile()
profiler.enable()

grid = is_valid_grid(grid)["grid"]

profiler.disable()

stats = pstats.Stats(profiler)
stats.sort_stats("cumtime")
stats.print_stats(20)

# grid = is_valid_grid(grid)["grid"]
print_grid(grid)
print(get_time(grid))
