from typing import List, Tuple, Dict, Set
import numpy as np
import heapq
from math import sqrt


def print_grid(grid):
    width = max(len(str(x)) for row in grid for x in row)

    for row in grid:
        print(" ".join(f"{x:>{width}}" for x in row))

def calculate_heuristic(pos1: Tuple[int, int], pos2: Tuple[int, int]) -> float:
    """
    Calculate the estimated distance between two points using Euclidean distance.
    """
    x1, y1 = pos1
    x2, y2 = pos2
    return sqrt((x2 - x1)**2 + (y2 - y1)**2)
def get_valid_neighbors(grid: np.ndarray, position: Tuple[int, int]) -> List[Tuple[int, int]]:
    """
    Get all valid neighboring positions in the grid.
    
    Args:
        grid: 2D numpy array where 0 represents walkable cells and 1 represents obstacles
        position: Current position (x, y)
    
    Returns:
        List of valid neighboring positions
    """
    x, y = position
    rows, cols = grid.shape
    
    # All possible moves (including diagonals)
    possible_moves = [
        (x+1, y), (x-1, y),    # Right, Left
        (x, y+1), (x, y-1),    # Up, Down
    ]
    
    return [
        (nx, ny) for nx, ny in possible_moves
        if 0 <= nx < rows and 0 <= ny < cols  # Within grid bounds
        and grid[nx, ny] == 0                # Not an obstacle
    ]
def reconstruct_path(goal_node: Dict) -> List[Tuple[int, int]]:
    """
    Reconstruct the path from goal to start by following parent pointers.
    """
    path = []
    current = goal_node
    
    while current is not None:
        path.append(current['position'])
        current = current['parent']
        
    return path[::-1]  # Reverse to get path from start to goal

def create_node(position: Tuple[int, int], g: float = float('inf'), 
                h: float = 0.0, parent: Dict = None) -> Dict:
    """
    Create a node for the A* algorithm.
    
    Args:
        position: (x, y) coordinates of the node
        g: Cost from start to this node (default: infinity)
        h: Estimated cost from this node to goal (default: 0)
        parent: Parent node (default: None)
    
    Returns:
        Dictionary containing node information
    """
    return {
        'position': position,
        'g': g,
        'h': h,
        'f': g + h,
        'parent': parent
    }
    
def find_path(grid: np.ndarray, start: Tuple[int, int], 
              goal: Tuple[int, int]) -> List[Tuple[int, int]]:
    start_node = create_node(position=start, g=0, h=calculate_heuristic(start, goal))
     # Initialize open and closed sets
    open_list = [(start_node['f'], start)]  # Priority queue
    open_dict = {start: start_node}         # For quick node lookup
    closed_set = set()                      # Explored nodes
    
    while open_list:
        # Get node with lowest f value
        _, current_pos = heapq.heappop(open_list)
        current_node = open_dict[current_pos]
        
        if current_pos == goal:
            return reconstruct_path(current_node)
        
        closed_set.add(current_pos)
        
        # Explore neighbors
        for neighbor_pos in get_valid_neighbors(grid, current_pos):
            # Skip if already explored
            if neighbor_pos in closed_set:
                continue
            
            tentative_g = current_node['g'] + calculate_heuristic(current_pos, neighbor_pos)
            
            if neighbor_pos not in open_dict:
                neighbor = create_node(
                    position=neighbor_pos,
                    g=tentative_g,
                    h=calculate_heuristic(neighbor_pos, goal),
                    parent=current_node
                )
                heapq.heappush(open_list, (neighbor['f'], neighbor_pos))
                open_dict[neighbor_pos] = neighbor
            elif tentative_g < open_dict[neighbor_pos]['g']:
                # Found a better path to the neighbor
                neighbor = open_dict[neighbor_pos]
                neighbor['g'] = tentative_g
                neighbor['f'] = tentative_g + neighbor['h']
                neighbor['parent'] = current_node
    return []  # No path found

import matplotlib.pyplot as plt
def visualize_path(grid: np.ndarray, path: List[Tuple[int, int]]):
    """
    Visualize the grid and found path.
    """
    plt.figure(figsize=(10, 10))
    plt.imshow(grid, cmap='binary')
    
    if path:
        path = np.array(path)
        plt.plot(path[:, 1], path[:, 0], 'b-', linewidth=3, label='Path')
        plt.plot(path[0, 1], path[0, 0], 'go', markersize=15, label='Start')
        plt.plot(path[-1, 1], path[-1, 0], 'ro', markersize=15, label='Goal')
    
    plt.grid(True)
    plt.legend(fontsize=12)
    plt.title("A* Pathfinding Result")
    plt.show()

def visualize_paths(grid: np.ndarray, paths: List[List[Tuple[int, int]]]):
    """
    Visualize the grid and found path.
    """
    plt.figure(figsize=(10, 10))
    plt.imshow(grid, cmap='binary')
    for path in paths:
        if path:
            path = np.array(path)
            plt.plot(path[:, 1], path[:, 0], 'b-', linewidth=3)
            plt.plot(path[0, 1], path[0, 0], 'go', markersize=15)
            plt.plot(path[-1, 1], path[-1, 0], 'ro', markersize=15)
    
    plt.grid(True)
    plt.legend(fontsize=12)
    plt.title("A* Pathfinding Result")
    plt.show()


starts = []
ends = []

grid = []

segments = []


with open("Day10.txt") as f:
    row_i = 0
    for line in f:
        if line == '\n':
            segments.append({"grid": np.array(grid), "starts" : starts, "ends" : ends})
            grid = []
            starts = []
            ends = []
            row_i = 0
            continue
        row = []
        col_i = 0
        line = line.strip('\n')
        for char in line:
            if char == '#':
                row.append(1)
            elif char == 'S':
                row.append(0)
                ends.append((row_i, col_i))
            elif char == '@':
                row.append(0)
                starts.append((row_i, col_i))
            else:
                row.append(0)
            col_i+=1
        grid.append(row)
        row_i+=1
segments.append({"grid": np.array(grid), "starts" : starts, "ends" : ends})


for segment in segments:
    paths = []
    for i in range(len(segment["starts"])):
        start_pos = segment["starts"][i]
        goal_pos = segment["ends"][i]
        
        # Find the path
        path = find_path(segment["grid"], start_pos, goal_pos)
        if path:
            print(f"Path found with {len(path)} steps!")
            # visualize_path(segment["grid"], path)
            paths.append(path)
        else:
            print("No path found!")
            # visualize_path(segment["grid"], [start_pos, goal_pos])
    # visualize_paths(segment["grid"], paths)
    segment["paths"] = paths


for segement in segments:
    grid_score = {}
    for path in segement["paths"]:
        path = path[::-1]
        for i in range(len(path)):
            grid_score[path[i]] = i
    
    while True:
        change = False
        for row in range(len(segement["grid"])):
            for col in range(len(segement["grid"][0])):
                if segement["grid"][row][col] == 0 and not((row, col) in grid_score):
                    if (row-1, col) in grid_score:
                        grid_score[(row, col)] = grid_score[(row-1, col)] + 1
                        change = True
                        continue 
                    if (row+1, col) in grid_score:
                        grid_score[(row, col)] = grid_score[(row+1, col)] + 1
                        change = True
                        continue 
                    if (row, col-1) in grid_score:
                        grid_score[(row, col)] = grid_score[(row, col-1)] + 1
                        change = True
                        continue 
                    if (row, col+1) in grid_score:
                        grid_score[(row, col)] = grid_score[(row, col+1)] + 1
                        change = True
                        continue 
        if not change:
            break
    for row in range(len(segement["grid"])):
        for col in range(len(segement["grid"][0])):
            if (row, col) in grid_score:
                segement["grid"][row][col] = grid_score[(row, col)]
        
    # print_grid(segement["grid"])
    segement["score"] = grid_score
    print('\n')




segment = segments[0]

robotPositions = segment["starts"]
grid_score = segement["score"]
moves = ""
moves = []
while True:
    print_grid(segement["grid"])
    total_score = [0, 0, 0, 0]
    for pos in robotPositions:
        row, col = pos
        directions = [
            (row+1, col), (row-1, col),    # Down, Up
            (row, col+1), (row, col-1),    # right, left
        ]
        directionScore = []
        for dir in directions:
            if dir in grid_score:
                directionScore.append(grid_score[dir])
            else:
                directionScore.append(grid_score[pos])
        print(directionScore)
        print(pos)
        total_score = [a + b for a, b in zip(directionScore, total_score)]
        
    smallest = min(total_score)
    indices = [i for i, value in enumerate(total_score) if value == smallest]
    
    if len(indices) > 1:
        print("A Move has a tie investigate")
    print(indices)
    if smallest == 0:
        break
    
    break

print(total_score)