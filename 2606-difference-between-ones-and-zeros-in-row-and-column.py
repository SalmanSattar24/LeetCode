# # 2606 - Difference Between Ones and Zeros in Row and Column
#
# Difficulty: Medium
#
# You are given a 0-indexed m x n binary matrix grid.
#
# A 0-indexed m x n difference matrix diff is created with the following
# procedure:
#
#
# Let the number of ones in the ith row be onesRowi. Let the number of ones in the
# jth column be onesColj. Let the number of zeros in the ith row be zerosRowi. Let
# the number of zeros in the jth column be zerosColj. diff[i][j] = onesRowi +
# onesColj - zerosRowi - zerosColj
#
#
# Return the difference matrix diff.
#
#
# Example 1:
#
#
# Input: grid = [[0,1,1],[1,0,1],[0,0,1]] Output: [[0,0,4],[0,0,4],[-2,-2,2]]
# Explanation:
# - diff[0][0] = onesRow0 + onesCol0 - zerosRow0 - zerosCol0 = 2 + 1 - 1 - 2 = 0
# - diff[0][1] = onesRow0 + onesCol1 - zerosRow0 - zerosCol1 = 2 + 1 - 1 - 2 = 0
# - diff[0][2] = onesRow0 + onesCol2 - zerosRow0 - zerosCol2 = 2 + 3 - 1 - 0 = 4
# - diff[1][0] = onesRow1 + onesCol0 - zerosRow1 - zerosCol0 = 2 + 1 - 1 - 2 = 0
# - diff[1][1] = onesRow1 + onesCol1 - zerosRow1 - zerosCol1 = 2 + 1 - 1 - 2 = 0
# - diff[1][2] = onesRow1 + onesCol2 - zerosRow1 - zerosCol2 = 2 + 3 - 1 - 0 = 4
# - diff[2][0] = onesRow2 + onesCol0 - zerosRow2 - zerosCol0 = 1 + 1 - 2 - 2 = -2
# - diff[2][1] = onesRow2 + onesCol1 - zerosRow2 - zerosCol1 = 1 + 1 - 2 - 2 = -2
# - diff[2][2] = onesRow2 + onesCol2 - zerosRow2 - zerosCol2 = 1 + 3 - 2 - 0 = 2
#
#
# Example 2:
#
#
# Input: grid = [[1,1,1],[1,1,1]] Output: [[5,5,5],[5,5,5]] Explanation:
# - diff[0][0] = onesRow0 + onesCol0 - zerosRow0 - zerosCol0 = 3 + 2 - 0 - 0 = 5
# - diff[0][1] = onesRow0 + onesCol1 - zerosRow0 - zerosCol1 = 3 + 2 - 0 - 0 = 5
# - diff[0][2] = onesRow0 + onesCol2 - zerosRow0 - zerosCol2 = 3 + 2 - 0 - 0 = 5
# - diff[1][0] = onesRow1 + onesCol0 - zerosRow1 - zerosCol0 = 3 + 2 - 0 - 0 = 5
# - diff[1][1] = onesRow1 + onesCol1 - zerosRow1 - zerosCol1 = 3 + 2 - 0 - 0 = 5
# - diff[1][2] = onesRow1 + onesCol2 - zerosRow1 - zerosCol2 = 3 + 2 - 0 - 0 = 5
#
#
#
# Constraints:
#
#
# m == grid.length n == grid[i].length 1 <= m, n <= 105 1 <= m * n <= 105
# grid[i][j] is either 0 or 1.
#

from typing import List

class Solution:
    def onesMinusZeros(self, grid: List[List[int]]) -> List[List[int]]:
        # Get the number of rows (m) and columns (n) in the matrix
        m = len(grid)
        n = len(grid[0])

        # Initialize trackers to count the number of 1's in each row and column
        row_sum_tracker = [0] * m
        col_sum_tracker = [0] * n

        # These variables temporarily accumulate row and column sums
        row_sum = 0
        col_sum = 0

        # Step 1: Count 1s in each row and column
        for r in range(m):
            for c in range(n):
                # Accumulate the number of 1s for the current row
                row_sum += grid[r][c]

                # When we're at the end of a row, save the row sum and reset for the next
                if c == n - 1:
                    row_sum_tracker[r] = row_sum
                    row_sum = 0  # Reset for the next row

                # Meanwhile, add 1s to the column tracker
                col_sum_tracker[c] += grid[r][c]

        # Step 2: Construct the result matrix using the difference formula
        res = [[0] * n for _ in range(m)]

        for r in range(m):  # Iterate over each row
            for c in range(n):  # Iterate over each column

                # Count of 1s in the current row (row r)
                ones_row_r = row_sum_tracker[r]

                # Count of 1s in the current column (column c)
                ones_col_c = col_sum_tracker[c]

                # Since total elements in a row = n, 0s in this row = n - ones
                zeros_row_r = n - ones_row_r

                # Since total elements in a column = m, 0s in this column = m - ones
                zeros_col_c = m - ones_col_c

                # Final formula from problem:
                # diff[r][c] = (# of 1s in row r) + (# of 1s in col c)
                #            - (# of 0s in row r) - (# of 0s in col c)
                #
                # This simplifies the difference in balance of 1s vs. 0s affecting cell (r, c)
                res[r][c] = ones_row_r + ones_col_c - zeros_row_r - zeros_col_c
            
        return res

