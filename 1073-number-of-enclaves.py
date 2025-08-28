# # 1073 - Number of Enclaves
#
# Difficulty: Medium
#
# You are given an m x n binary matrix grid, where 0 represents a sea cell and 1
# represents a land cell.
#
# A move consists of walking from one land cell to another adjacent
# (4-directionally) land cell or walking off the boundary of the grid.
#
# Return the number of land cells in grid for which we cannot walk off the
# boundary of the grid in any number of moves.
#
#
# Example 1:
#
#
# Input: grid = [[0,0,0,0],[1,0,1,0],[0,1,1,0],[0,0,0,0]] Output: 3 Explanation:
# There are three 1s that are enclosed by 0s, and one 1 that is not enclosed
# because its on the boundary.
#
#
# Example 2:
#
#
# Input: grid = [[0,1,1,0],[0,0,1,0],[0,0,1,0],[0,0,0,0]] Output: 0 Explanation:
# All 1s are either on the boundary or can reach the boundary.
#
#
#
# Constraints:
#
#
# m == grid.length n == grid[i].length 1 <= m, n <= 500 grid[i][j] is either 0 or
# 1.
#

class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c):
            if (
                r < 0 or r == ROWS or
                c < 0 or c == COLS or
                (r, c) in visited or
                grid[r][c] == 0
            ):
                return 0
            
            visited.add((r, c))
            res = 1

            res += dfs(r + 1, c)
            res += dfs(r - 1, c)
            res += dfs(r, c + 1)
            res += dfs(r, c - 1)

            return res

        land, edge_land = 0, 0
        visited = set()
        for r in range(ROWS):
            for c in range(COLS):
                land += grid[r][c]
                if (grid[r][c] == 1 and (r, c) not in visited and
                    c in [0, COLS - 1] or r in [0, ROWS - 1]):
                    edge_land += dfs(r, c)

        return land - edge_land