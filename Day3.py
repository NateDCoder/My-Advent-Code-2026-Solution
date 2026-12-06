with open("Day3.txt") as f:
    grid = []
    for line in f:
        row = []
        for c in line:
            if c == ".":
                row.append(0)
            if c == "#":
                row.append(1)
        grid.append(row)
    # grid = [
    #     [1, 1, 1, 1, 1, 1],
    #     [1, 1, 1, 1, 1, 1],
    #     [1, 1, 1, 1, 1, 1],
    #     [1, 1, 1, 1, 1, 1],
    #     [1, 1, 1, 1, 1, 1],
    #     [1, 1, 1, 1, 1, 1]
    # ]
    total_squares = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == 0:
                continue

            for col_check in range(len(grid[0]) - col - 1):
                col_check += col + 1
                for row_check in range(len(grid) - row):
                    row_check += row
                    # print(row, col, row_check, col_check)
                    if grid[row_check][col_check] == 1:
                        diff_x = col_check - col
                        diff_y = row_check - row
                        if row + diff_x + diff_y >= len(grid):
                            continue
                        if col - diff_y < 0:
                            continue

                        if (
                            grid[row + diff_x][col - diff_y] == 1
                            and grid[row + diff_x + diff_y][col + diff_x - diff_y] == 1
                        ):
                            total_squares += 1
                            print("Square there")

    print(total_squares)
    # print(len(grid[0]))
