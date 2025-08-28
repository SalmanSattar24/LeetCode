# # 74 - Search a 2D Matrix
#
# Difficulty: Medium
#
# You are given an m x n integer matrix matrix with the following two properties:
#
#
# Each row is sorted in non-decreasing order. The first integer of each row is
# greater than the last integer of the previous row.
#
#
# Given an integer target, return true if target is in matrix or false otherwise.
#
# You must write a solution in O(log(m * n)) time complexity.
#
#
# Example 1:
#
#
# Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3 Output: true
#
#
# Example 2:
#
#
# Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13 Output:
# false
#
#
#
# Constraints:
#
#
# m == matrix.length n == matrix[i].length 1 <= m, n <= 100 -104 <= matrix[i][j],
# target <= 104
#

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Get the number of rows and columns in the matrix
        ROWS, COLS = len(matrix), len(matrix[0])

        # Initialize the left and right pointers for binary search
        left, right = 0, (ROWS * COLS) - 1

        # Perform binary search
        while left <= right:
            # Calculate the middle index
            mid = left + (right - left) // 2

            # Convert the middle index to row and column indices
            row, col = divmod(mid, COLS)

            # Compare the target with the middle element
            if matrix[row][col] == target:
                return True  # Target found
            elif matrix[row][col] < target:
                left = mid + 1  # Search in the right half
            else:
                right = mid - 1  # Search in the left half

        # Target not found
        return False