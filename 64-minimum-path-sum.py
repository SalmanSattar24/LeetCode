# # 64 - Minimum Path Sum
#
# Difficulty: Medium
#
# Given a m x n grid filled with non-negative numbers, find a path from top left
# to bottom right, which minimizes the sum of all numbers along its path.
#
# Note: You can only move either down or right at any point in time.
#
#
# Example 1:
#
#
# Input: grid = [[1,3,1],[1,5,1],[4,2,1]] Output: 7 Explanation: Because the path
# 1 → 3 → 1 → 1 → 1 minimizes the sum.
#
#
# Example 2:
#
#
# Input: grid = [[1,2,3],[4,5,6]] Output: 12
#
#
#
# Constraints:
#
#
# m == grid.length n == grid[i].length 1 <= m, n <= 200 0 <= grid[i][j] <= 200
#

class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        for row in range(m - 1, -1, -1):
            for col in range(n - 1, -1, -1):
                # if there is a path to both right and down, check both
                if row + 1 < m and col + 1 < n:
                    grid[row][col] += min(grid[row][col + 1], grid[row + 1][col])
                # if there is a path to the right, check right
                elif col + 1 < n:
                    grid[row][col] += grid[row][col + 1]
                # if there is a path down, check down
                elif row + 1 < m:
                    grid[row][col] += grid[row + 1][col]
     
        return grid[0][0]
                