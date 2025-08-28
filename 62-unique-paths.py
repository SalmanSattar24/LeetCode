# # 62 - Unique Paths
#
# Difficulty: Medium
#
# There is a robot on an m x n grid. The robot is initially located at the top-
# left corner (i.e., grid[0][0]). The robot tries to move to the bottom-right
# corner (i.e., grid[m - 1][n - 1]). The robot can only move either down or right
# at any point in time.
#
# Given the two integers m and n, return the number of possible unique paths that
# the robot can take to reach the bottom-right corner.
#
# The test cases are generated so that the answer will be less than or equal to 2
# * 109.
#
#
# Example 1:
#
#
# Input: m = 3, n = 7 Output: 28
#
#
# Example 2:
#
#
# Input: m = 3, n = 2 Output: 3 Explanation: From the top-left corner, there are a
# total of 3 ways to reach the bottom-right corner:
# 1. Right -> Down -> Down
# 2. Down -> Down -> Right
# 3. Down -> Right -> Down
#
#
#
# Constraints:
#
#
# 1 <= m, n <= 100
#

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # dp = [[0 for j in range(n + 1)] for i in range(m + 1)]
        # dp[m-1][n-1] = 1
        # # print(dp)

        # for r in range(m - 1, -1, -1):
        #     for c in range(n - 1, -1, -1):
        #         dp[r][c] = max(dp[r][c], dp[r+1][c] + dp[r][c+1])
        # # print(dp)

        # return dp[0][0]

        row = [1] * n

        for r in range(m - 1):
            new_row = [1] * n
            for c in range(n - 2, -1, -1):
                new_row[c] = new_row[c+1] + row[c]
            row = new_row
        
        return row[0]