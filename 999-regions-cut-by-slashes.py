# # 999 - Regions Cut By Slashes
#
# Difficulty: Medium
#
# An n x n grid is composed of 1 x 1 squares where each 1 x 1 square consists of a
# '/', '\', or blank space ' '. These characters divide the square into contiguous
# regions.
#
# Given the grid grid represented as a string array, return the number of regions.
#
# Note that backslash characters are escaped, so a '\' is represented as '\\'.
#
#
# Example 1:
#
#
# Input: grid = [" /","/ "] Output: 2
#
#
# Example 2:
#
#
# Input: grid = [" /","  "] Output: 1
#
#
# Example 3:
#
#
# Input: grid = ["/\\","\\/"] Output: 5 Explanation: Recall that because \
# characters are escaped, "\\/" refers to \/, and "/\\" refers to /\.
#
#
#
# Constraints:
#
#
# n == grid.length == grid[i].length 1 <= n <= 30 grid[i][j] is either '/', '\',
# or ' '.
#

class Solution:
    def regionsBySlashes(self, grid: List[str]) -> int:
        """
        Count regions formed by slashes in grid
        Time: O(n^2) where n is grid size
        Space: O(n^2) for expanded grid
        """
        # Expand grid to 3x size to represent slashes properly
        grid_size = len(grid)
        # Initialize with 0s (empty space)
        expanded_grid = [[0] * (grid_size * 3) for _ in range(grid_size * 3)]

        # Convert slashes to walls in expanded grid
        for r in range(grid_size):
            for c in range(grid_size):
                # Calculate base position in 3x3 expansion
                base_row = r * 3    # Row start in expanded grid
                base_col = c * 3    # Column start in expanded grid

                # Handle forward slash '/'
                # Creates diagonal from top-right to bottom-left
                if grid[r][c] == '/':
                    expanded_grid[base_row][base_col + 2] = 1     # Top right
                    expanded_grid[base_row + 1][base_col + 1] = 1 # Middle
                    expanded_grid[base_row + 2][base_col] = 1     # Bottom left
                
                # Handle backslash '\'
                # Creates diagonal from top-left to bottom-right
                elif grid[r][c] == '\\':
                    expanded_grid[base_row][base_col] = 1         # Top left
                    expanded_grid[base_row + 1][base_col + 1] = 1 # Middle
                    expanded_grid[base_row + 2][base_col + 2] = 1 # Bottom right
        
        # Possible movement directions for flood fill
        directions = [
            [0, 1],   # Right
            [0, -1],  # Left
            [-1, 0],  # Up
            [1, 0]    # Down
        ]

        def flood_fill(row: int, col: int) -> None:
            """
            BFS flood fill to mark connected regions
            Args:
                row: Starting row
                col: Starting column
            """
            # Initialize queue with starting position
            queue = deque([(row, col)])
            expanded_grid[row][col] = -1  # Mark as visited

            # Process cells level by level
            while queue:
                cur_row, cur_col = queue.popleft()
                
                # Check all four directions
                for dr, dc in directions:
                    new_row = cur_row + dr
                    new_col = cur_col + dc
                    boundary = len(expanded_grid)

                    # Validate move:
                    # 1. Within grid boundaries
                    # 2. Cell is unvisited (== 0)
                    if (0 <= new_row < boundary and 
                        0 <= new_col < boundary and 
                        expanded_grid[new_row][new_col] == 0):
                        # Mark as visited and add to queue
                        expanded_grid[new_row][new_col] = -1
                        queue.append((new_row, new_col))

        # Count distinct regions using flood fill
        regions = 0
        # Scan entire expanded grid
        for r in range(len(expanded_grid)):
            for c in range(len(expanded_grid)):
                # Found unvisited cell (new region)
                if expanded_grid[r][c] == 0:
                    regions += 1           # Increment region count
                    flood_fill(r, c)       # Fill entire region
        
        return regions