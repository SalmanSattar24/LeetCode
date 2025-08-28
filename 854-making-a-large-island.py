# # 854 - Making A Large Island
#
# Difficulty: Hard
#
# You are given an n x n binary matrix grid. You are allowed to change at most one
# 0 to be 1.
#
# Return the size of the largest island in grid after applying this operation.
#
# An island is a 4-directionally connected group of 1s.
#
#
# Example 1:
#
#
# Input: grid = [[1,0],[0,1]] Output: 3 Explanation: Change one 0 to 1 and connect
# two 1s, then we get an island with area = 3.
#
#
# Example 2:
#
#
# Input: grid = [[1,1],[1,0]] Output: 4 Explanation: Change the 0 to 1 and make
# the island bigger, only one island with area = 4.
#
# Example 3:
#
#
# Input: grid = [[1,1],[1,1]] Output: 4 Explanation: Can't change any 0 to 1, only
# one island with area = 4.
#
#
#
# Constraints:
#
#
# n == grid.length n == grid[i].length 1 <= n <= 500 grid[i][j] is either 0 or 1.
#

class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:
        
        def print_2d_grid(grid):
            # Determine the number of rows and columns
            rows = len(grid)
            cols = len(grid[0]) if rows > 0 else 0
            
            # Calculate the maximum width of any value in the grid for proper spacing
            if rows > 0:
                max_width = max(
                    len(str(grid[i][j]))  # Convert each value to a string and get its length
                    for i in range(rows)  # Iterate over each row
                    for j in range(cols)  # Iterate over each column in the row
                )
            else:
                max_width = 0  # If the grid is empty, set max_width to 0
            
            # Define the border of the grid
            border = "+" + ("-" * (max_width + 2) + "+") * cols
            
            # Print the grid
            for i in range(rows):
                print(border)  # Print the border
                row_str = "|"
                for j in range(cols):
                    # Center the value within the cell
                    cell_value = str(grid[i][j]).center(max_width)
                    row_str += f" {cell_value} |"
                print(row_str)  # Print the row
            print(border)  # Print the final border


        
         # Initialize island tracking
        island_number = 2          # Start at 2 to differentiate from original 1s
        island_map = {}           # Maps island number -> size
        n = len(grid)             # Grid dimensions
        
        def dfs(row: int, col: int) -> None:
            """
            DFS to mark connected land cells with island number
            Args:
                row: Current row position
                col: Current column position
            """
            # Validate cell is in bounds and unvisited land
            if (0 <= row < n and 
                0 <= col < n and 
                grid[row][col] == 1):
                
                # Track island size
                if island_number not in island_map:
                    island_map[island_number] = 1  # First cell of island
                else:
                    island_map[island_number] += 1  # Add to existing island
                
                # Mark cell as part of current island
                grid[row][col] = island_number
                
                # Recursively explore all 4 directions
                dfs(row + 1, col)  # Down
                dfs(row - 1, col)  # Up
                dfs(row, col + 1)  # Right
                dfs(row, col - 1)  # Left
        
        # First pass: Mark and measure all islands
        biggest_island = 1  # Track maximum size found
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:  # Found unmarked land
                    dfs(r, c)  # Mark all connected land
                    biggest_island = max(biggest_island, 
                                       island_map[island_number])
                    island_number += 1  # Prepare for next island
        
        # Movement directions for checking neighbors
        directions = [
            [-1, 0], # Up
            [1, 0],  # Down
            [0, -1], # Left
            [0, 1],  # Right
        ]
        seen_islands = set()  # Track unique islands around zero
        
        # Second pass: Try converting each zero
        for row in range(n):
            for col in range(n):
                if grid[row][col] == 0:  # Found water cell
                    total_area = 1  # Count current cell if converted
                    
                    # Check all adjacent cells
                    for dr, dc in directions:
                        new_row, new_col = row + dr, col + dc
                        
                        # Valid neighbor that's part of unseen island
                        if (0 <= new_row < n and 
                            0 <= new_col < n and 
                            grid[new_row][new_col] not in seen_islands and 
                            grid[new_row][new_col] != 0):
                            
                            # Add island size to potential area
                            total_area += island_map[grid[new_row][new_col]]
                            seen_islands.add(grid[new_row][new_col])
                    
                    # Update maximum if better
                    biggest_island = max(biggest_island, total_area)
                    seen_islands.clear()  # Reset for next zero
        
        return biggest_island
        
        # Print the grid 
        print_2d_grid(grid)