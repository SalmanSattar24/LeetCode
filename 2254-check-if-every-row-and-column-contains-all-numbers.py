# # 2254 - Check if Every Row and Column Contains All Numbers
#
# Difficulty: Easy
#
# An n x n matrix is valid if every row and every column contains all the integers
# from 1 to n (inclusive).
#
# Given an n x n integer matrix matrix, return true if the matrix is valid.
# Otherwise, return false.
#
#
# Example 1:
#
#
# Input: matrix = [[1,2,3],[3,1,2],[2,3,1]] Output: true Explanation: In this
# case, n = 3, and every row and column contains the numbers 1, 2, and 3. Hence,
# we return true.
#
#
# Example 2:
#
#
# Input: matrix = [[1,1,1],[1,2,3],[1,2,3]] Output: false Explanation: In this
# case, n = 3, but the first row and the first column do not contain the numbers 2
# or 3. Hence, we return false.
#
#
#
# Constraints:
#
#
# n == matrix.length == matrix[i].length 1 <= n <= 100 1 <= matrix[i][j] <= n
#

from typing import List

class Solution:
    def checkValid(self, matrix: List[List[int]]) -> bool:
        # Get the size of the matrix (n x n)
        n = len(matrix)

        # Initialize a list of empty sets for tracking unique values in each row
        row_set = [set() for _ in range(n)]

        # Initialize a list of empty sets for tracking unique values in each column
        col_set = [set() for _ in range(n)]

        # Traverse each cell in the matrix
        for r in range(n):            # Loop through each row
            for c in range(n):        # Loop through each column within the row
                num = matrix[r][c]    # Grab the current value at row r, column c

                # Check if the current number already exists in the corresponding row or column set
                if num in row_set[r] or num in col_set[c]:
                    return False      # If duplicated, the matrix is invalid

                # Add the number to its corresponding row and column set
                row_set[r].add(num)
                col_set[c].add(num)

            #     # Optional optimization: After finishing last row, ensure columns have correct count
            #     if r == n - 1 and len(col_set[c]) != n:
            #         return False

            # # After processing each row, check that the row set size matches expected count
            # if len(row_set[r]) != n:
            #     return False

        # If all rows and columns contain exactly the numbers 1 to n, return True
        return True
