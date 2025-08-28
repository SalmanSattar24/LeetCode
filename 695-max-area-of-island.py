# # 695 - Max Area of Island
#
# Difficulty: Medium
#
# You are given an m x n binary matrix grid. An island is a group of 1's
# (representing land) connected 4-directionally (horizontal or vertical.) You may
# assume all four edges of the grid are surrounded by water.
#
# The area of an island is the number of cells with a value 1 in the island.
#
# Return the maximum area of an island in grid. If there is no island, return 0.
#
#
# Example 1:
#
#
# Input: grid = [[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,
# 1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],[0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,
# 0,0,0,0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]]
# Output: 6 Explanation: The answer is not 11, because the island must be
# connected 4-directionally.
#
#
# Example 2:
#
#
# Input: grid = [[0,0,0,0,0,0,0,0]] Output: 0
#
#
#
# Constraints:
#
#
# m == grid.length n == grid[i].length 1 <= m, n <= 50 grid[i][j] is either 0 or
# 1.
#

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        ROWS, COLS = len(grid), len(grid[0])
        max_island = 0
        visited = set()

        def dfs(r, c):

            if (
                r < 0 or r == ROWS or
                c < 0 or c == COLS or
                (r, c) in visited or 
                grid[r][c] == 0
            ):
                return 0
            
            visited.add((r, c))
            area = 1

            area += dfs(r + 1, c)
            area += dfs(r - 1, c)
            area += dfs(r, c + 1)
            area += dfs(r, c - 1)

            return area

        
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    island = dfs(row, col)
                    max_island = max(max_island, island)
        
        return max_island