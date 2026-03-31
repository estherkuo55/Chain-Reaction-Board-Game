# copy over your a1_partd.py file here
#    Main Author(s): Esther Kuo, Heqing Xu
#    Main Reviewer(s):

from a1_partc import Queue

def get_overflow_list(grid):
    # get the number of rows and cols in the grid
    rows = len(grid)
    cols = len(grid[0])
    #initialize empty list
    overflow_cells = []

    for row in range(rows):
        for col in range(cols):
            value = abs(grid[row][col]) # get value
            neighbor = 0
            # check if current has neighbor 
            if row > 0:
                neighbor += 1
            if row < rows - 1:
                neighbor += 1
            if col > 0:
                neighbor += 1
            if col < cols - 1:
                neighbor += 1
            # overflow cell
            if value >= neighbor:
                overflow_cells.append((row, col))
    # if no overflow
    if not overflow_cells:
        return None
    else:
        return overflow_cells


def overflow(grid, a_queue):
    overflow_count = 0
    
    while True:
        # Check if all elements are either non-negative or non-positive
        all_non_negative = True
        all_non_positive = True

        for row in grid:
            for value in row:
                if value < 0:
                    all_non_negative = False
                if value > 0:
                    all_non_positive = False
            if not all_non_negative and not all_non_positive:
                break

        if all_non_negative or all_non_positive:
            return overflow_count
        
        # Get the list of positions where overflow occurs
        overflow_list = get_overflow_list(grid)
        if not overflow_list:
            return overflow_count
        
        # Check if the overflow is positive
        is_positive = grid[overflow_list[0][0]][overflow_list[0][1]] > 0

        # Set overflow positions to 0
        for i, j in overflow_list:
            grid[i][j] = 0

        # Process adjacent elements
        def update_cell(row, col, is_positive):
            if is_positive:
                grid[row][col] = abs(grid[row][col]) + 1
            else:
                grid[row][col] = -abs(grid[row][col]) - 1

        for i, j in overflow_list:
            if i > 0:
                update_cell(i - 1, j, is_positive)
            if i < len(grid) - 1:
                update_cell(i + 1, j, is_positive)
            if j > 0:
                update_cell(i, j - 1, is_positive)
            if j < len(grid[0]) - 1:
                update_cell(i, j + 1, is_positive)
        # Record the current grid state and enqueue it
        final_grid = [row[:] for row in grid]
        a_queue.enqueue(final_grid)
        # Increment the overflow counter
        overflow_count += 1
