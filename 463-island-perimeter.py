# # 463 - Island Perimeter
#
# Difficulty: Easy
#
# You are given row x col grid representing a map where grid[i][j] = 1 represents
# land and grid[i][j] = 0 represents water.
#
# Grid cells are connected horizontally/vertically (not diagonally). The grid is
# completely surrounded by water, and there is exactly one island (i.e., one or
# more connected land cells).
#
# The island doesn't have "lakes", meaning the water inside isn't connected to the
# water around the island. One cell is a square with side length 1. The grid is
# rectangular, width and height don't exceed 100. Determine the perimeter of the
# island.
#
#
# Example 1:
#
#
# Input: grid = [[0,1,0,0],[1,1,1,0],[0,1,0,0],[1,1,0,0]] Output: 16 Explanation:
# The perimeter is the 16 yellow stripes in the image above.
#
#
# Example 2:
#
#
# Input: grid = [[1]] Output: 4
#
#
# Example 3:
#
#
# Input: grid = [[1,0]] Output: 4
#
#
#
# Constraints:
#
#
# row == grid.length col == grid[i].length 1 <= row, col <= 100 grid[i][j] is 0 or
# 1. There is exactly one island in grid.
#

class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c):
            if (r, c) in visited:
                return 0

            if (
                r < 0 or r == ROWS or
                c < 0 or c == COLS or
                grid[r][c] == 0
            ):
                return 1
                
            visited.add((r, c))
            
            res = 0

            res += dfs(r + 1, c)
            res += dfs(r - 1, c)
            res += dfs(r, c + 1)
            res += dfs(r, c - 1)

            return res
        
        visited = set()
        perimeter = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r, c) not in visited:
                    perimeter += dfs(r, c)
        
        return perimeter